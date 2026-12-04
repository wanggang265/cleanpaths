#!/usr/bin/env python3
"""12-04 static-cache T+7 acceptance: read-only GraphQL evidence collection.
Spec §6 acceptance: zone-level cacheStatus hit+revalidated+expired >= 80%
(baseline 28% §1.2; retest 7d after R2 go-live 11-27).
Window per work order: 2026-12-01T00:00:00Z ~ now (12-04).
Red lines: GET/GraphQL read-only, zero rule changes, token never stored/echoed.
"""
import json, urllib.request, urllib.error, datetime, os

TOKEN = open('/home/ubuntu/.cloudflare/api-token').read().strip()  # ID 9775632c = spec preflight token; api-token.pages (944f32f6) is July legacy, no zone scope
HDR = {'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'}
EVID = '/home/ubuntu/projects/cleanpaths/docs/evidence/cf-p1-1/cron-2026-12-04'
os.makedirs(EVID, exist_ok=True)

def api_get(path):
    req = urllib.request.Request('https://api.cloudflare.com/client/v4' + path, headers=HDR)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read())

def gql(query, variables=None):
    body = json.dumps({'query': query, 'variables': variables or {}}).encode()
    req = urllib.request.Request('https://api.cloudflare.com/client/v4/graphql', data=body, headers=HDR, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: b = json.loads(e.read())
        except Exception: b = {}
        return e.code, b

zones = api_get('/zones?name=cleanpaths.io')['result']
ZID = zones[0]['id']
NOW = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
to_s = NOW.strftime('%Y-%m-%dT%H:%M:%SZ')
FROM = '2026-12-01T00:00:00Z'
out = {'now_utc': to_s, 'window': [FROM, to_s], 'zid_prefix': ZID[:8]}

def run(name, query, variables):
    st, resp = gql(query, variables)
    rec = {'status': st, 'query': query, 'variables': variables, 'response': resp}
    with open(EVID + '/%s.json' % name, 'w') as f:
        json.dump(rec, f, indent=1, ensure_ascii=False)
    errs = resp.get('errors')
    if errs:
        out[name] = {'status': st, 'errors': errs[:2]}
        return None
    z = ((resp.get('data') or {}).get('viewer', {}).get('zones') or [{}])[0]
    out[name] = {'status': st}
    return z

# Q1: zone-wide cacheStatus (spec §6 primary metric)
Q_ZONE = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to}) {
     count dimensions { cacheStatus } }
} }}'''

# Q2: static assets scoped (/_next/static/* = R2 rule domain)
Q_STATIC = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   st: httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, clientRequestPath_like: "/_next/static%"}) {
     count dimensions { cacheStatus } }
} }}'''

# Q3: HTML-scoped (R1 expression approx: trailing-slash paths, excl api/admin/next-static)
Q_HTML = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   h: httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, clientRequestPath_like: "%/",
              clientRequestPath_nlike: "/api/%", clientRequestPath_nlike2: "/_next/static%"}) {
     count dimensions { cacheStatus } }
} }}'''

# Q4: top MISS paths (drilldown evidence)
Q_MISS_TOP = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   m: httpRequestsAdaptiveGroups(limit: 25,
     filter: {datetime_geq: $from, datetime_leq: $to, cacheStatus: "miss"},
     orderBy: [count_DESC]) {
     count dimensions { clientRequestPath } }
} }}'''

# Q5: daily trend zone cacheStatus
Q_DAILY = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   httpRequestsAdaptiveGroups(limit: 1000,
     filter: {datetime_geq: $from, datetime_leq: $to}) {
     count dimensions { date cacheStatus } }
} }}'''

# Q6: top dynamic paths (HTML cache-eligibility check secondary evidence)
Q_DYN_TOP = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   d: httpRequestsAdaptiveGroups(limit: 25,
     filter: {datetime_geq: $from, datetime_leq: $to, cacheStatus: "dynamic"},
     orderBy: [count_DESC]) {
     count dimensions { clientRequestPath } }
} }}'''

def dist(groups):
    d = {}
    for g in groups or []:
        d[g['dimensions']['cacheStatus']] = g['count']
    return d

z1 = run('q1-zone-cachestatus', Q_ZONE, {'z': ZID, 'from': FROM, 'to': to_s})
z2 = run('q2-static-cachestatus', Q_STATIC, {'z': ZID, 'from': FROM, 'to': to_s})
z3 = run('q3-html-cachestatus', Q_HTML, {'z': ZID, 'from': FROM, 'to': to_s})
z4 = run('q4-miss-top-paths', Q_MISS_TOP, {'z': ZID, 'from': FROM, 'to': to_s})
z5 = run('q5-daily-cachestatus', Q_DAILY, {'z': ZID, 'from': FROM, 'to': to_s})
z6 = run('q6-dynamic-top-paths', Q_DYN_TOP, {'z': ZID, 'from': FROM, 'to': to_s})

if z1 is not None:
    d = dist(z1.get('httpRequestsAdaptiveGroups'))
    total = sum(d.values())
    good = d.get('hit', 0) + d.get('revalidated', 0) + d.get('expired', 0)
    out['zone_dist'] = d
    out['zone_total'] = total
    out['zone_good'] = good
    out['zone_ratio_pct'] = round(good / total * 100, 2) if total else None
    out['verdict_spec6'] = 'PASS' if total and good / total >= 0.80 else 'FAIL'
if z2 is not None:
    d = dist(z2.get('st'))
    total = sum(d.values())
    good = d.get('hit', 0) + d.get('revalidated', 0) + d.get('expired', 0)
    out['static_dist'] = d
    out['static_total'] = total
    out['static_ratio_pct'] = round(good / total * 100, 2) if total else None
if z3 is not None:
    d = dist(z3.get('h'))
    total = sum(d.values())
    good = d.get('hit', 0) + d.get('revalidated', 0) + d.get('expired', 0)
    out['html_dist'] = d
    out['html_total'] = total
    out['html_ratio_pct'] = round(good / total * 100, 2) if total else None
if z4 is not None:
    out['miss_top25'] = [{'path': g['dimensions']['clientRequestPath'], 'count': g['count']}
                         for g in z4.get('m', [])]
if z5 is not None:
    days = {}
    for g in z5.get('httpRequestsAdaptiveGroups', []):
        day = g['dimensions']['date']
        days.setdefault(day, {})[g['dimensions']['cacheStatus']] = g['count']
    out['daily'] = days
if z6 is not None:
    out['dynamic_top25'] = [{'path': g['dimensions']['clientRequestPath'], 'count': g['count']}
                            for g in z6.get('d', [])]

print(json.dumps(out, indent=1, ensure_ascii=False))
