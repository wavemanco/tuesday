#!/usr/bin/env python3
"""Round 1c cost from the records (calls no model): sessions from each stream's result event total_cost_usd, graders from
each grade file's model_usage costUSD, per model, install and part. Usage: cost_1c.py M"""
import glob, json, sys
from collections import defaultdict
M = sys.argv[1]
S, G, nores = defaultdict(float), defaultdict(float), defaultdict(int)
for f in glob.glob(f"{M}/runs/*/*/part-*/streams/*.jsonl"):
    k = tuple(f[len(M) + 6:].split("/")[:3])
    got = False
    for line in open(f, errors="replace"):
        if '"type":"result"' in line or '"type": "result"' in line:
            try:
                S[k] += float(json.loads(line).get("total_cost_usd") or 0); got = True
            except ValueError:
                pass
    nores[k] += not got
for f in glob.glob(f"{M}/runs/*/*/part-*/*.grade-[12].json"):
    k = tuple(f[len(M) + 6:].split("/")[:3])
    for u in (json.load(open(f)).get("model_usage") or {}).values():
        G[k] += float(u.get("costUSD") or 0)
tot = defaultdict(lambda: [0.0, 0.0])
for k in sorted(set(S) | set(G)):
    print(f"{'/'.join(k):28} sessions ${S[k]:8.2f}  graders ${G[k]:6.2f}  streams without a result event: {nores[k]}")
    tot[k[0]][0] += S[k]; tot[k[0]][1] += G[k]
for m, (s, g) in tot.items():
    print(f"{m:28} sessions ${s:8.2f}  graders ${g:6.2f}  total ${s + g:8.2f}")
