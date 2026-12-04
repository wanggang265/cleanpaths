#!/usr/bin/env python3
"""12-04 acceptance follow-up: index.txt family classification + HTML proxy fix.
Read-only GraphQL + read-only GET header probes. No rule changes. No token echo.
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
out = {'now_utc': to_s, 'window': [FROM, to_s]}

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

# Q3-fix: HTML proxy = trailing-slash paths (R1 expression approx; api/admin rarely end in '/')
Q_HTML = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   h: httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, clientRequestPath_like: "%/"}) {
     count dimensions { cacheStatus } }
} }}'''

# Q7: index.txt family total + cacheStatus + status codes
Q_IDXTXT = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   t: httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, clientRequestPath_like: "%index.txt"}) {
     count dimensions { cacheStatus } }
   s: httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, clientRequestPath_like: "%index.txt"}) {
     count dimensions { edgeResponseStatus } }
} }}'''

# Q8: index.txt family top paths + daily
Q_IDXTXT_TOP = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   p: httpRequestsAdaptiveGroups(limit: 15,
     filter: {datetime_geq: $from, datetime_leq: $to, clientRequestPath_like: "%index.txt"}) {
     count dimensions { clientRequestPath } }
} }}'''

# Q9: HTML proxy by status (404 fallback pollution check for trailing-slash set)
Q_HTML_STATUS = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   hs: httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, clientRequestPath_like: "%/"}) {
     count dimensions { cacheStatus edgeResponseStatus } }
} }}'''

z3 = run('q3fix-html-cachestatus', Q_HTML, {'z': ZID, 'from': FROM, 'to': to_s})
z7 = run('q7-indextxt-family', Q_IDXTXT, {'z': ZID, 'from': FROM, 'to': to_s})
z8 = run('q8-indextxt-top', Q_IDXTXT_TOP, {'z': ZID, 'from': FROM, 'to': to_s})
z9 = run('q9-html-status-x', Q_HTML_STATUS, {'z': ZID, 'from': FROM, 'to': to_s})

def dist(groups):
    d = {}
    for g in groups or []:
        d[g['dimensions']['cacheStatus']] = g['count']
    return d

if z3:
    d = dist(z3.get('h'))
    t = sum(d.values()); good = d.get('hit',0)+d.get('revalidated',0)+d.get('expired',0)
    out['html_proxy_dist'] = d; out['html_proxy_ratio_pct'] = round(good/t*100,2) if t else None
if z7:
    out['indextxt_cache_dist'] = dist(z7.get('t'))
    out['indextxt_status_dist'] = {g['dimensions']['edgeResponseStatus']: g['count'] for g in z7.get('s',[])}
if z8:
    out['indextxt_top15'] = [{'path': g['dimensions']['clientRequestPath'], 'count': g['count']} for g in z8.get('p',[])]
if z9:
    out['html_proxy_status_x'] = [{'cache': g['dimensions']['cacheStatus'], 'status': g['dimensions']['edgeResponseStatus'], 'count': g['count']} for g in z9.get('hs',[])]

print(json.dumps(out, indent=1, ensure_ascii=False))
