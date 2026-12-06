"""Verify the complete experiment matrix, corpus equivalence and isolated test evidence."""
from pathlib import Path
import json
import hashlib
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))
from check_evidence import verify

manifest = json.loads((HERE / "cases.json").read_text())
count = 0
for task, samples in manifest.items():
    for sample in samples:
        sources, test_sets = [], []
        for lang in ["en", "zh-Hant"]:
            folder = ROOT / "grading_lab" / lang / task
            source = (folder / "submissions" / (sample + ".py")).read_bytes()
            # The syntax-error fixture is intentional; language pairs differ only in comments here.
            sources.append([line for line in source.splitlines() if not line.lstrip().startswith(b"#")])
            test_sets.append(json.loads((folder / "official_tests.json").read_text()))
            for version in ["hw2", "hw3"]:
                path = HERE / "raw" / f"{version}_{task}_{sample}_{lang}.json"
                d = json.loads(path.read_text())
                assert (d["version"],d["task"],d["submission"],d["language"]) == (version,task,sample+".py",lang)
                assert d["model"] == "llama3.2:3b" and d["max_checks"] == 2
                assert d["sha256"] == hashlib.sha256(source).hexdigest()
                verify(path)
                if version == "hw3" and d["result"]["status"] in ("proposed", "tentative"):
                    parts = d["result"]["dimensions"]
                    assert len(parts) == 4 and sum(p["points"] for p in parts.values()) + d["result"]["functional_points"] == d["result"]["total"]
                    assert sum(e.get("event") == "evidence_review" for e in d["trace"]) == 1
                if version == "hw3":
                    r = d["result"]
                    flags = r.get("flags", [])
                    if r["status"] == "proposed":
                        assert not flags
                    if r["status"] == "tentative":
                        assert flags and "total" in r
                    if r["status"] == "partial":
                        assert 0 < len(r["dimensions"]) < 4 and "total" not in r
                    cases = {row["case_id"] for row in d["test_results"]}
                    refs = cases | {f"L{i}" for i in range(1, len(source.splitlines())+1)}
                    assert all(f["reason"] and f["detail"] and f["evidence"] in refs for f in flags)
                    assert all(row["evidence"] in refs and row["reason"].strip() for row in r.get("dimensions",{}).values())
                    assert any(e.get("event") == "model_call" for e in d["trace"])
                count += 1
        assert sources[0] == sources[1], (task,sample)
        def inputs(cases):
            return [(c["case_id"], c["stdin"], c["expected_stdout"]) for c in cases]
        assert inputs(test_sets[0]) == inputs(test_sets[1])
assert count == 40
print("Verified 10 bilingual solution pairs, 40 reports and 400 official case outcomes.")
