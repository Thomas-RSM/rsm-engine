#!/bin/bash
# post.sh <key>  -> publish one blog post and the blog hub, then gate both. One post at a time; never run two copies.
cd "$(dirname "$0")/.."; K=$1; B=https://relevantsearchmedia.com/wp-json; S=rsm-theme/import/site.json; T=$(mktemp)
python3 -I ../plan/13-blog/plan.py || { echo "PLAN CLASH"; exit 1; }
python3 -I build.py >/dev/null && python3 -I qa/figures.py | tail -1 && python3 -I build.py | tail -2 | head -1
python3 -I qa/lint.py blog $K | tail -4
P=$(curl -s -m 300 -X POST "$B/wp/v2/media" -H "Content-Disposition: attachment; filename=rsm-theme.zip" -H "Content-Type: application/zip" --data-binary @dist/rsm-theme.zip | python3 -c "import sys,json;print(json.load(sys.stdin)['id'])")
echo "theme: $(curl -s -m 300 -X POST "$B/rsm/v1/deploy" -H 'Content-Type: application/json' -d "{\"media\":$P,\"kind\":\"theme\"}")"
python3 -I -c "import json;s=json.load(open('$S'));ps=[p for p in s['pages'] if p['key'] in ('blog','$K')];assert len(ps)==2;json.dump({'pages':ps,'overwrite':True},open('$T','w'))"
curl -s -m 300 -X POST "$B/rsm/v1/push" -H 'Content-Type: application/json' --data-binary @$T | cut -c1-300; echo
sleep 25; for n in 1 2; do for u in /blog/ /blog/$K/; do curl -s -o /dev/null -m 40 "https://relevantsearchmedia.com$u"; done; done
for u in /blog/$K/ /blog/; do ./qa/run.sh $u 2>&1 | grep -E 'FAIL [0-9]|^FAIL|GATE'; done
