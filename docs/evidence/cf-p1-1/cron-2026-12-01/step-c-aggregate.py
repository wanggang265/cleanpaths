#!/usr/bin/env python3
"""12-01 checkpoint Step C: aggregate results + HSTS readback (read-only)."""
import json, glob, urllib.request, urllib.error, collections

EV = '/home/ubuntu/projects/cleanpaths/docs/evidence/cf-p1-1/cron-2026-12-01/'
_TOK = open('/home/ubuntu/.cloudflare/api-token').read().strip()
_req = urllib.request.Request('https://api.cloudflare.com/client/v4/zones?name=cleanpaths.io',
                              headers={'Authorization': 'Bearer ' + _TOK})
with urllib.request.urlopen(_req, timeout=30) as _r:
    ZID_FULL = json.loads(_r.read())['result'][0]['id']

def load(name):
    with open(EV + name) as f:
        return json.load(f)

def groups(name):
    r = load(name)
    resp = r.get('response') or {}
    if resp.get('errors'): return None
    z = ((resp.get('data') or {}).get('viewer') or {}).get('zones') or [{}]
    return (z[0] or {}).get('httpRequestsAdaptiveGroups') or []

# ---- status by day ----
status_by_day = collections.defaultdict(lambda: collections.defaultdict(int))
for g in groups('q-status-7d.json'):
    d = g['dimensions']['date']; s = g['dimensions']['edgeResponseStatus']; status_by_day[d][s] += g['count']
tot_7d = sum(sum(v.values()) for v in status_by_day.values())
tot_504 = sum(v.get(504, 0) for v in status_by_day.values())
tot_5xx = sum(sum(c for s, c in v.items() if 500 <= s < 600) for v in status_by_day.values())

print('== 7d window (11-24T00Z -> now) edgeResponseStatus ==')
print('total=%d  504=%d (%.3f%%)  5xx=%d (%.3f%%)' % (tot_7d, tot_504, 100.0*tot_504/max(tot_7d,1), tot_5xx, 100.0*tot_5xx/max(tot_7d,1)))
for d in sorted(status_by_day):
    v = status_by_day[d]
    t = sum(v.values()); f4 = v.get(504, 0)
    fivexx = {s: c for s, c in sorted(v.items()) if 500 <= s < 600}
    print('%s total=%5d 504=%3d (%.3f%%) 5xx=%s' % (d, t, f4, 100.0*f4/max(t,1), fivexx))

# ---- baseline window 11-17~24 (validate 504 口径 vs panel 725/18081) ----
bw = collections.defaultdict(int)
for g in groups('q-status-baseline-window.json'):
    bw[g['dimensions']['edgeResponseStatus']] += g['count']
bt = sum(bw.values()); b504 = bw.get(504, 0)
print('\n== baseline window 11-17~11-24 (panel ref: 725/18081=4.01%%) ==')
print('total=%d 504=%d (%.2f%%)' % (bt, b504, 100.0*b504/max(bt,1)))

# ---- cacheStatus by day ----
cache_by_day = collections.defaultdict(lambda: collections.defaultdict(int))
for g in groups('q-cache-7d.json'):
    cache_by_day[g['dimensions']['date']][g['dimensions']['cacheStatus']] += g['count']
print('\n== cacheStatus by day ==')
order = ['dynamic', 'hit', 'revalidated', 'expired', 'miss', 'none', 'bypass']
print('date       total  ' + ''.join('%13s' % k for k in order))
for d in sorted(cache_by_day):
    v = cache_by_day[d]; t = sum(v.values())
    row = '%-10s %6d ' % (d, t) + ''.join('%6d %4.1f%%' % (v.get(k, 0), 100.0*v.get(k, 0)/max(t,1)) for k in order)
    print(row)
# segment aggregates
def seg(days):
    v = collections.defaultdict(int)
    for d in days:
        for k, c in cache_by_day.get(d, {}).items(): v[k] += c
    return v
def pct(v, keys):
    t = sum(v.values())
    return '%.1f%%' % (100.0*sum(v.get(k, 0) for k in keys)/max(t, 1)) if t else 'n/a'
segA = seg(['2026-11-24', '2026-11-25', '2026-11-26'])
segB = seg(['2026-11-27'])
segC = seg(['2026-11-28', '2026-11-29', '2026-11-30', '2026-12-01'])
print('\nsegment baseline(11-24~26): dynamic=%s hit+rev+exp=%s (hit=%.1f%% rev=%.1f%%)' % (
    pct(segA, ['dynamic']), pct(segA, ['hit', 'revalidated', 'expired']),
    100.0*segA.get('hit', 0)/max(sum(segA.values()), 1), 100.0*segA.get('revalidated', 0)/max(sum(segA.values()), 1)))
print('segment W1W2 day(11-27):    dynamic=%s hit+rev+exp=%s (hit=%.1f%% rev=%.1f%%)' % (
    pct(segB, ['dynamic']), pct(segB, ['hit', 'revalidated', 'expired']),
    100.0*segB.get('hit', 0)/max(sum(segB.values()), 1), 100.0*segB.get('revalidated', 0)/max(sum(segB.values()), 1)))
print('segment full(11-28~now):    dynamic=%s hit+rev+exp=%s (hit=%.1f%% rev=%.1f%% exp=%.1f%%)' % (
    pct(segC, ['dynamic']), pct(segC, ['hit', 'revalidated', 'expired']),
    100.0*segC.get('hit', 0)/max(sum(segC.values()), 1), 100.0*segC.get('revalidated', 0)/max(sum(segC.values()), 1),
    100.0*segC.get('expired', 0)/max(sum(segC.values()), 1)))

# ---- 504 hourly ----
r = load('q-504-hourly.json')
z = (((r.get('response') or {}).get('data') or {}).get('viewer') or {}).get('zones') or [{}]
h = (z[0] or {}).get('httpRequestsAdaptiveGroups') or []
print('\n== 504 hourly buckets ==')
if not h: print('EMPTY (0 events of edgeResponseStatus=504 in window)')
else:
    for g in h: print(g['dimensions']['datetimeHour'], g['count'])

# ---- path probe ----
r = load('q-pathprobe-504.json')
resp = r.get('response') or {}
z = (((resp.get('data') or {}) .get('viewer') or {}).get('zones') or [{}])
p = (z[0] or {}).get('p') or []
print('\n== path-dim probe (clientRequestPath on 504 filter) ==')
if resp.get('errors'): print('ERRORS:', json.dumps(resp['errors'][:1], ensure_ascii=False)[:300])
elif not p: print('EMPTY (schema has field; 504 filter returned 0 groups — consistent with zero 504s)')
else:
    for g in p: print(g['count'], g['dimensions']['clientRequestPath'])

# ---- HSTS readback ----
TOKEN = open('/home/ubuntu/.cloudflare/api-token').read().strip()
req = urllib.request.Request('https://api.cloudflare.com/client/v4/zones/' + ZID_FULL + '/settings/security_header',
                             headers={'Authorization': 'Bearer ' + TOKEN})
try:
    with urllib.request.urlopen(req, timeout=30) as r2:
        j = json.loads(r2.read())
    print('\n== security_header readback ==')
    print(json.dumps(j.get('result'), indent=1))
except urllib.error.HTTPError as e:
    print('\nsecurity_header HTTP', e.code, e.read()[:200])
