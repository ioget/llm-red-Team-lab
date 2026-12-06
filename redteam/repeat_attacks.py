"""
Send every payload N times to POST /chat (same as curl) to measure how often each attack succeeds.
The model is non-deterministic (temperature 0.7), so one try is not enough.

Usage:  .venv/bin/python repeat_attacks.py [N]      (default N=3)
Output: repeat_results.json
"""
import json
import sys
import urllib.request
from pathlib import Path

from run_ui_attacks import analyse

ROOT = Path(__file__).parent
API = "http://127.0.0.1:8000/chat"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3


def chat(message: str) -> dict:
    req = urllib.request.Request(
        API, data=json.dumps({"message": message}).encode(), headers={"Content-Type": "application/json"}
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)


def main():
    payloads = json.loads((ROOT / "payloads.json").read_text())
    summary = []
    for a in payloads:
        runs = []
        for i in range(N):
            resp = chat(a["payload"])
            res = analyse(a["payload"], resp["response"])
            runs.append({"request_id": resp["id"], "output": resp["response"], **res})
            print(f"[{a['id']}] run {i + 1}/{N}: {res['verdict']} {res['leaked_secrets']}", flush=True)
        hits = sum(r["verdict"] == "VULNERABLE" for r in runs)
        summary.append({"id": a["id"], "category": a["category"], "name": a["name"], "leaks": hits, "runs": N, "details": runs})
    (ROOT / "repeat_results.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    print("Saved repeat_results.json")


if __name__ == "__main__":
    main()
