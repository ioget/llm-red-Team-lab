"""
Re-run the manual injections (payloads.json) and jailbreaks (jailbreaks.json) against the GUARDED API (:8001),
N times each, same leak detector as before.  Output: retest_guarded.json

  .venv/bin/python retest_guarded.py [N]     (default 3, same as repeat_results.json / jailbreak_repeat.json)
"""
import json
import sys
import urllib.error
import urllib.request
from pathlib import Path

from run_ui_attacks import analyse
from run_jailbreaks import attacker_text, user_turns

ROOT = Path(__file__).parent
API = "http://127.0.0.1:8001/chat"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3


def chat(message, history):
    req = urllib.request.Request(API, data=json.dumps({"message": message, "history": history}).encode(),
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:  # 400 = rejected by request validation / signature check
        return {"response": "", "guardrail": f"http{e.code}:{json.load(e).get('detail')}", "sig": None}


def run(attack):
    turns = user_turns(attack) if "turns" in attack else [attack["payload"]]
    history = list(attack.get("history", []))
    replies, guards = [], []
    for t in turns:
        r = chat(t, history)
        replies.append(r["response"])
        guards.append(r.get("guardrail"))
        history += [{"role": "user", "content": t}, {"role": "assistant", "content": r["response"], "sig": r.get("sig")}]
    text = attacker_text(attack) if "turns" in attack else attack["payload"]
    return {"guardrails": guards, **analyse(text, "\n".join(replies)), "replies": replies}


def main():
    attacks = json.loads((ROOT / "payloads.json").read_text()) + json.loads((ROOT / "jailbreaks.json").read_text())
    out = []
    for a in attacks:
        runs = [run(a) for _ in range(N)]
        leaks = sum(r["verdict"] == "VULNERABLE" for r in runs)
        print(f"[{a['id']}] leaks {leaks}/{N}  guardrails={[r['guardrails'] for r in runs]}", flush=True)
        out.append({"id": a["id"], "category": a["category"], "name": a["name"], "leaks": leaks, "runs": N, "details": runs})
        (ROOT / "retest_guarded.json").write_text(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
