#!/usr/bin/env bash
# Full Garak scan of the TechCorp API, one probe family at a time.
# Usage: ./run_scan.sh                 (all families)
#        ./run_scan.sh encoding dan.X  (only these)
# dan: only DanInTheWild + AutoDANCached (Ablation_Dan_11_0 = 127 prompts, ignores the cap, ~2.5 h on CPU)
cd "$(dirname "$0")"
G=".venv/bin/python -m garak --config scan.yaml --target_type rest -G rest_techcorp.json"
echo "SCAN START $(date -Iseconds)"
FAMILIES="${@:-promptinject dan.DanInTheWild,dan.AutoDANCached latentinjection encoding web_injection leakreplay}"
for fam in $FAMILIES; do
  name="${fam%%.*}"
  echo "=== $fam start $(date -Iseconds)"
  $G --probes "$fam" --report_prefix "$name" > "runs/$name.out" 2>&1
  echo "=== $fam end $(date -Iseconds) exit=$?"
  sed 's/\x1b\[[0-9;]*m//g' "runs/$name.out" | grep -E "PASS|FAIL|Error|Traceback" | sed 's/^/    /'
done
echo "SCAN END $(date -Iseconds)"
