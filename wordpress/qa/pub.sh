#!/bin/bash
# pub.sh <key>=<url> [<key>=<url> ...]  -> build, install the theme (for new figures), publish the named pages, gate each one in turn. Never run two copies.
cd "$(dirname "$0")/.."; B=https://relevantsearchmedia.com/wp-json; S=rsm-theme/import/site.json; T=$(mktemp)
python3 -I ../plan/13-blog/plan.py >/dev/null || { echo "BLOG PLAN CLASH"; exit 1; }
python3 -I ../plan/14-landing/plan.py >/dev/null || { echo "LANDING PLAN CLASH"; exit 1; }
python3 -I build.py >/dev/null && python3 -I qa/figures.py | tail -1 && python3 -I build.py >/dev/null
KEYS=""; for a in "$@"; do KEYS="$KEYS ${a%%=*}"; done
python3 -I qa/lint.py $KEYS | tail -3
P=$(curl -s -m 300 -X POST "$B/wp/v2/media" -H "Content-Disposition: attachment; filename=rsm-theme.zip" -H "Content-Type: application/zip" --data-binary @dist/rsm-theme.zip | python3 -c "import sys,json;print(json.load(sys.stdin)['id'])")
echo "theme: $(curl -s -m 300 -X POST "$B/rsm/v1/deploy" -H 'Content-Type: application/json' -d "{\"media\":$P,\"kind\":\"theme\"}")"
python3 -I -c "import json,sys;k=sys.argv[1].split();s=json.load(open('$S'));ps=[p for p in s['pages'] if p['key'] in k];assert len(ps)==len(k),[p['key'] for p in ps];json.dump({'pages':ps,'overwrite':True},open('$T','w'))" "$KEYS"
curl -s -m 300 -X POST "$B/rsm/v1/push" -H 'Content-Type: application/json' --data-binary @$T | python3 -c "import sys,json;print([(l.get('page'),l.get('state'),l.get('url','')[30:]) for l in json.load(sys.stdin)['log']])"
sleep 40; for n in 1 2 3 4; do for a in "$@"; do curl -s -o /dev/null -m 40 "https://relevantsearchmedia.com${a#*=}"; done; done
for a in "$@"; do ./qa/run.sh ${a#*=} 2>&1 | grep -E 'FAIL [0-9]|^FAIL|GATE'; done
