"""Run the frozen sample list; preserve complete traces and resume by cell."""
import argparse
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
parser = argparse.ArgumentParser()
parser.add_argument("version", choices=["hw2", "hw3"])
args = parser.parse_args()
out = HERE / "raw"
out.mkdir(exist_ok=True)
for task, samples in json.loads((HERE / "cases.json").read_text()).items():
    for sample in samples:
        for lang in ("en", "zh-Hant"):
            path = out / f"{args.version}_{task}_{sample}_{lang}.json"
            if path.exists() and json.loads(path.read_text())["result"]["status"] != "pending":
                continue
            cmd = [sys.executable, "grade.py", "--version", args.version,
                   "--lang", lang, "--task", task, "--sample", sample]
            proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            trace = proc.stdout.splitlines()[-1] if proc.stdout else ""
            if not trace.startswith("Trace: "):
                sys.exit(proc.stderr or proc.stdout or "Missing trace")
            report = (ROOT / trace.removeprefix("Trace: ")).read_text()
            tmp = path.with_suffix(".tmp")
            tmp.write_text(report)
            tmp.replace(path)
            print(path.name, json.loads(report)["result"]["status"], flush=True)
            if proc.returncode:
                sys.exit(proc.stdout + proc.stderr)
