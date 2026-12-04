#!/usr/bin/env python3
"""12-04 acceptance final drill: full dynamic accounting, static MISS cold-fill
evidence, trailing-slash 504 cluster attribution. Read-only GraphQL. No token echo.
"""
import json, urllib.request, urllib.error, datetime, os

TOKEN = open('/home/ubuntu/.cloudflare/api-token').read().strip()
HDR = {'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'}
EVID = '/home/ubuntu/projects/cleanpaths/docs/evidence/cf-p1-1/cron-2026-12-04'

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

ZID = api_get('/zones?name=cleanpaths.io')['result'][0]['id']
to_s = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).strftime('%Y-%m-%dT%H:%M:%SZ')
FROM = '2026-12-01T00:00:00Z'
out = {'now_utc': to_s}

def run(name, query, variables):
    st, resp = gql(query, variables)
    with open(EVID + '/%s.json' % name, 'w') as f:
        json.dump({'status': st, 'query': query, 'variables': variables, 'response': resp}, f, indent=1, ensure_ascii=False)
    if resp.get('errors'):
        out[name] = {'status': st, 'errors': resp['errors'][:2]}
        return None
    z = ((resp.get('data') or {}).get('viewer', {}).get('zones') or [{}])[0]
    out[name] = {'status': st}
    return z

# Q10: dynamic by edgeResponseStatus (account for the whole dynamic bucket)
Q_DYN_STATUS = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, cacheStatus: "dynamic"}) {
     count dimensions { edgeResponseStatus } }
} }}'''

# Q11: dynamic NOT index.txt: top 50 after excluding idx family (use nlike? schema-safe: query top 100 paths and filter client-side)
Q_DYN_TOP100 = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, cacheStatus: "dynamic"},
     orderBy: [count_DESC]) {
     count dimensions { clientRequestPath } }
} }}'''

# Q12: static (_next/static) MISS top paths = cold-fill evidence
Q_STATIC_MISS = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   m: httpRequestsAdaptiveGroups(limit: 50,
     filter: {datetime_geq: $from, datetime_leq: $to, cacheStatus: "miss",
              clientRequestPath_like: "/_next/static%"}) {
     count dimensions { clientRequestPath } }
} }}'''

# Q13: trailing-slash 504 cluster: top paths + daily
Q_TS504 = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   p: httpRequestsAdaptiveGroups(limit: 20,
     filter: {datetime_geq: $from, datetime_leq: $to, edgeResponseStatus: 504,
              clientRequestPath_like: "%/"}) {
     count dimensions { clientRequestPath } }
   d: httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, edgeResponseStatus: 504,
              clientRequestPath_like: "%/"}) {
     count dimensions { date } }
} }}'''

z10 = run('q10-dynamic-status', Q_DYN_STATUS, {'z': ZID, 'from': FROM, 'to': to_s})
z11 = run('q11-dynamic-top100', Q_DYN_TOP100, {'z': ZID, 'from': FROM, 'to': to_s})
z12 = run('q12-static-miss-top', Q_STATIC_MISS, {'z': ZID, 'from': FROM, 'to': to_s})
z13 = run('q13-ts504-attribution', Q_TS504, {'z': ZID, 'from': FROM, 'to': to_s})

if z10:
    out['dynamic_by_status'] = {g['dimensions']['edgeResponseStatus']: g['count'] for g in z10.get('httpRequestsAdaptiveGroups', [])}
if z11:
    paths = [{'path': g['dimensions']['clientRequestPath'], 'count': g['count']} for g in z11.get('httpRequestsAdaptiveGroups', [])]
    out['dynamic_top100_sum'] = sum(p['count'] for p in paths)
    idx = sum(p['count'] for p in paths if p['path'].endswith('index.txt'))
    out['dynamic_indextxt_share'] = idx
    nonidx = [p for p in paths if not p['path'].endswith('index.txt')][:40]
    out['dynamic_nonindextxt_top40'] = nonidx
if z12:
    out['static_miss_top50_sum'] = sum(g['count'] for g in z12.get('m', []))
    out['static_miss_top20'] = [{'path': g['dimensions']['clientRequestPath'], 'count': g['count']} for g in z12.get('m', [])[:20]]
if z13:
    out['ts504_top20'] = [{'path': g['dimensions']['clientRequestPath'], 'count': g['count']} for g in z13.get('p', [])]
    out['ts504_daily'] = {g['dimensions']['date']: g['count'] for g in z13.get('d', [])}

print(json.dumps(out, indent=1, ensure_ascii=False))
