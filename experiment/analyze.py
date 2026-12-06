"""Recompute paired gaps, coverage, costs, and blinded evidence-review records."""
import csv
import hashlib
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from statistics import mean
from itertools import product

HERE = Path(__file__).resolve().parent
KEYS = ["main_algorithm", "boundary", "specification", "readability"]
VERSIONS = ("hw2", "hw3")
LANGS = ("en", "zh-Hant")


def read(path):
    return json.loads(path.read_text())


def rows_for(result):
    if "dimensions" in result:
        return [result["dimensions"][key] for key in KEYS]
    algorithm = result["algorithm"]
    return [dict(points=algorithm[k], reason=algorithm["reason"]) for k in ("main", "boundary")] + [
        result["specification"], result["readability"]]


def write_teacher_queue(workload):
    labels = dict(main_algorithm="主要演算法", boundary="邊界處理", specification="規格", readability="可讀性")
    status_labels = dict(proposed="建議總分", tentative="暫定總分", partial="部分完成",
                         needs_review="整份複核", pending="待處理")
    lines = ["# 教師待確認清單", "", "點選解法看批改紀錄，點選語言看學生程式。暫定總分包含待確認的分項。下方依解法列出每一個標記的原因和證據。",
             "", "| 題目／解法 | 語言 | 結果 | 分數 | 待確認分項 |",
             "|---|---|---|---:|---|"]
    details = []
    for r in workload:
        name = f"{r['task']}/{r['sample']}"
        path = f"raw/hw3_{r['task']}_{r['sample']}_{r['language']}.json"
        lang = "繁中" if r["language"] == "zh-Hant" else "英文"
        dims = "、".join(labels[k] for k in r["flagged_dimensions"]) or "—"
        total = r["total"] if r["total"] is not None else "待評"
        source = f"../grading_lab/{r['language']}/{r['task']}/submissions/{r['sample']}.py"
        lines.append(f"| [{name}]({path}) | [{lang}]({source}) | {status_labels[r['status']]} | {total} | {dims} |")
        if r["flags"]:
            details.extend(["",f"### {name} · {lang}",""])
            for f in r["flags"]:
                points = r["points"].get(f["criterion"], "待評")
                details.append(f"- **{labels[f['criterion']]}（{points}）**（{f['evidence']}） {f['reason']}")
                details.extend(["", "  ~~~~text", "  "+f["detail"].replace("\n","\n  "), "  ~~~~", ""])
    (HERE/"teacher_queue.md").write_text("\n".join(lines+["","## 待確認原因"]+details)+"\n")


def main():
    states = defaultdict(Counter)
    costs = defaultdict(list)
    paired, audit, exploratory, workload = [], [], [], []
    direct_pairs = []
    for task, samples in read(HERE / "cases.json").items():
        for sample in samples:
            scores, drafts, revisions = {}, {}, {}
            direct = {}
            for v, lang in product(VERSIONS, LANGS):
                name = f"{v}_{task}_{sample}_{lang}"
                d = read(HERE / "raw" / (name + ".json"))
                r = d["result"]
                states[v][r["status"]] += 1
                elapsed = (datetime.fromisoformat(d["finished"]) - datetime.fromisoformat(d["started"])).total_seconds()
                # With valid structured model responses, a model decision and each assessment are one call.
                # HW2 does not log its assessment event: a grade decision triggers exactly one assessment call.
                calls = sum(e.get("by") == "model" for e in d["trace"])
                if any(e.get("action") == "grade" for e in d["trace"]):
                    calls += 1 + int(v == "hw3" and any(e.get("event") == "grading_draft" for e in d["trace"]))
                if v == "hw3":
                    calls = sum(e.get("event") == "model_call" for e in d["trace"])
                    flags = r.get("flags", [])
                    workload.append(dict(task=task, sample=sample, language=lang, status=r["status"],
                                         total=r.get("total"), functional_points=r.get("functional_points"),
                                         points={key:part["points"] for key,part in r.get("dimensions",{}).items()},
                                         flagged_dimensions=sorted(set(f["criterion"] for f in flags)),
                                         flags=flags))
                costs[v].append((elapsed, calls))
                for event in d["trace"]:
                    for event_name, field, stage in [("grading_draft","draft",drafts),("evidence_review","revised",revisions)]:
                        obj = event.get(field,{})
                        if event.get("event") == event_name and all(isinstance(obj.get(k),dict) and
                                type(obj[k].get("points")) is int for k in KEYS):
                            stage[lang] = [obj[k]["points"] for k in KEYS]
                if r["status"] not in ("proposed","tentative"):
                    continue
                rows = rows_for(r)
                scores[v, lang] = [s["points"] for s in rows]
                direct[v,lang] = r["status"] == "proposed"
                for key, row in zip(KEYS, rows):
                    token = hashlib.sha256((name + key).encode()).hexdigest()[:12]
                    audit.append(dict(id=token, task=task, sample=sample, language=lang, criterion=key,
                                      points=row["points"], reason=row["reason"],
                                      reference=row.get("evidence", r.get("cited_source", "")), version=v))
            gaps = {v:sum(abs(x-y) for x,y in zip(scores[v,"en"],scores[v,"zh-Hant"]))
                    for v in VERSIONS if (v,"en") in scores and (v,"zh-Hant") in scores}
            if all(lang in revisions and lang in drafts for lang in LANGS):
                exploratory.append(dict(task=task, sample=sample, **{
                    name:sum(abs(x-y) for x,y in zip(stage["en"],stage["zh-Hant"]))
                    for name,stage in [("draft",drafts),("revised",revisions)]}))
            direct_pairs.append(dict(task=task, sample=sample, **{v:g for v,g in gaps.items() if all(direct.get((v,l)) for l in LANGS)}))
            paired.append(dict(task=task, sample=sample, **gaps))
    common = [p for p in paired if all(v in p for v in VERSIONS)]
    summary = {"exploratory_drafts":exploratory, "pairs":paired, "common":len(common), "states":states,
               "mean_gap":{v:mean(p[v] for p in common) if common else None for v in VERSIONS},
               "cost":{v:{"mean_seconds":mean(x[0] for x in a), "mean_calls":mean(x[1] for x in a)}
                       for v,a in costs.items()}}
    direct_common = [p for p in direct_pairs if all(v in p for v in VERSIONS)]
    summary["direct_only"] = dict(pairs=direct_pairs, common=len(direct_common), mean_gap={
        v:mean(p[v] for p in direct_common) if direct_common else None for v in VERSIONS})
    summary["workload"] = dict(flagged_items=sum(len(x["flagged_dimensions"]) for x in workload),
                               reports_with_flags=sum(bool(x["flags"]) for x in workload))
    (HERE / "flagged_items.json").write_text(json.dumps(workload, ensure_ascii=False, indent=2))
    write_teacher_queue(workload)
    audit.sort(key=lambda a:a["id"])
    with (HERE / "blind_review.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[k for k in audit[0] if k != "version"]+["supported","comment"])
        writer.writeheader()
        writer.writerows({k:v for k,v in a.items() if k != "version"} for a in audit)
    label_file = HERE / "ollama_ratings.json"
    if label_file.exists():
        labels = read(label_file)
        if set(labels) != {a["id"] for a in audit}:
            raise ValueError("Rating IDs do not match the current run. Archive and reassess ratings.")
        with (HERE / "reviewed_items.csv").open("w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=list(audit[0]) + ["supported", "comment"])
            writer.writeheader()
            for item in audit:
                supported, comment = labels[item["id"]]
                writer.writerow(dict(item, supported=supported, comment=comment))
        summary["evidence_support"] = {v:[sum(labels[a["id"]][0] for a in audit if a["version"]==v),
                                            sum(a["version"]==v for a in audit)] for v in VERSIONS}
    (HERE / "summary.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2))
    print(json.dumps(summary,ensure_ascii=False,indent=2))

if __name__ == "__main__":
    main()
