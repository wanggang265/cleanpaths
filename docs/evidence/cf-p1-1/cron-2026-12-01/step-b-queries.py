#!/usr/bin/env python3
"""12-01 checkpoint Step B: main data queries (read-only GraphQL).
Verified shapes: httpRequestsAdaptiveGroups dims{cacheStatus}+count (spec §1.2);
date/edgeResponseStatus/datetime_geq-leq verified via introspection step-a7.
"""
import json, urllib.request, urllib.error, datetime

TOKEN = open('/home/ubuntu/.cloudflare/api-token').read().strip()
HDR = {'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'}
ZID = None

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
NOW = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)
now_s = NOW.strftime('%Y-%m-%dT%H:%M:%SZ')
out = {'now_utc': now_s}

def run(name, query, variables, save=True):
    st, resp = gql(query, variables)
    rec = {'status': st, 'query': query, 'variables': variables, 'response': resp}
    if save:
        with open('/home/ubuntu/projects/cleanpaths/docs/evidence/cf-p1-1/cron-2026-12-01/%s.json' % name, 'w') as f:
            json.dump(rec, f, indent=1, ensure_ascii=False)
    errs = resp.get('errors')
    if errs:
        out[name] = {'status': st, 'errors': errs[:2]}
        return None
    out[name] = {'status': st}
    return ((resp.get('data') or {}).get('viewer', {}).get('zones') or [{}])[0]

Q_STATUS = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   httpRequestsAdaptiveGroups(limit: 10000,
     filter: {datetime_geq: $from, datetime_leq: $to}) {
     count
     dimensions { date edgeResponseStatus }
   }
 } }
}'''

Q_CACHE = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   httpRequestsAdaptiveGroups(limit: 10000,
     filter: {datetime_geq: $from, datetime_leq: $to}) {
     count
     dimensions { date cacheStatus }
   }
 } }
}'''

Q_504_HOURLY = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   httpRequestsAdaptiveGroups(limit: 10000,
     filter: {datetime_geq: $from, datetime_leq: $to, edgeResponseStatus: 504}) {
     count
     dimensions { datetimeHour }
   }
 } }
}'''

Q_PATHPROBE = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   p: httpRequestsAdaptiveGroups(limit: 10,
     filter: {datetime_geq: $from, datetime_leq: $to, edgeResponseStatus: 504}) {
     count
     dimensions { clientRequestPath }
   }
 } }
}'''

Q_BFM_ACTION = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   firewallEventsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, action: "block"}) {
     count
     dimensions { action }
   }
 } }
}'''

Q_BFM_SRC = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   firewallEventsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, action: "block"}) {
     count
     dimensions { source }
   }
 } }
}'''

Q_BFM_BOTCAT = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   firewallEventsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, action: "block"}) {
     count
     dimensions { verifiedBotCategory }
   }
 } }
}'''

Q_BFM_UA = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   firewallEventsAdaptiveGroups(limit: 20,
     filter: {datetime_geq: $from, datetime_leq: $to, action: "block"}) {
     count
     dimensions { userAgent }
   }
 } }
}'''

W7_FROM = '2026-11-24T00:00:00Z'
W7_TO = now_s
W_BASE_FROM = '2026-11-17T00:00:00Z'
W_BASE_TO = '2026-11-24T00:00:00Z'

r = run('q-status-7d', Q_STATUS, {'z': ZID, 'from': W7_FROM, 'to': W7_TO})
if r is not None: out['q-status-7d']['groups'] = len(r.get('httpRequestsAdaptiveGroups') or [])
r = run('q-cache-7d', Q_CACHE, {'z': ZID, 'from': W7_FROM, 'to': W7_TO})
if r is not None: out['q-cache-7d']['groups'] = len(r.get('httpRequestsAdaptiveGroups') or [])
r = run('q-status-baseline-window', Q_STATUS, {'z': ZID, 'from': W_BASE_FROM, 'to': W_BASE_TO})
if r is not None: out['q-status-baseline-window']['groups'] = len(r.get('httpRequestsAdaptiveGroups') or [])
r = run('q-504-hourly', Q_504_HOURLY, {'z': ZID, 'from': W7_FROM, 'to': W7_TO})
r = run('q-pathprobe-504', Q_PATHPROBE, {'z': ZID, 'from': W7_FROM, 'to': W7_TO})
r = run('q-bfm-action', Q_BFM_ACTION, {'z': ZID, 'from': '2026-11-27T00:00:00Z', 'to': now_s})
r = run('q-bfm-source', Q_BFM_SRC, {'z': ZID, 'from': '2026-11-27T00:00:00Z', 'to': now_s})
r = run('q-bfm-botcat', Q_BFM_BOTCAT, {'z': ZID, 'from': '2026-11-27T00:00:00Z', 'to': now_s})
r = run('q-bfm-ua', Q_BFM_UA, {'z': ZID, 'from': '2026-11-27T00:00:00Z', 'to': now_s})

print(json.dumps(out, indent=1, ensure_ascii=False))
