#!/usr/bin/env python3
"""12-01 checkpoint Step D: 504 characterization + static-only cache split (read-only)."""
import json, urllib.request, urllib.error

TOKEN = open('/home/ubuntu/.cloudflare/api-token').read().strip()
HDR = {'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'}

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

zid = json.loads(urllib.request.urlopen(urllib.request.Request(
    'https://api.cloudflare.com/client/v4/zones?name=cleanpaths.io',
    headers={'Authorization': 'Bearer ' + TOKEN}), timeout=30).read())['result'][0]['id']

NOW = '2026-12-01T01:33:29Z'
EV = '/home/ubuntu/projects/cleanpaths/docs/evidence/cf-p1-1/cron-2026-12-01/'

def run(name, q, v):
    st, resp = gql(q, v)
    with open(EV + name + '.json', 'w') as f:
        json.dump({'status': st, 'query': q, 'variables': v, 'response': resp}, f, indent=1)
    if resp.get('errors'):
        print(name, 'ERR', json.dumps(resp['errors'][0], ensure_ascii=False)[:220])
        return None
    z = ((resp.get('data') or {}).get('viewer') or {}).get('zones') or [{}]
    print(name, 'OK')
    return z[0]

Q_UA = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   ua: httpRequestsAdaptiveGroups(limit: 15,
     filter: {datetime_geq: $from, datetime_leq: $to, edgeResponseStatus: 504}) {
     count dimensions { userAgent } }
 } }
}'''
Q_COLO = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   co: httpRequestsAdaptiveGroups(limit: 15,
     filter: {datetime_geq: $from, datetime_leq: $to, edgeResponseStatus: 504}) {
     count dimensions { coloCode } }
 } }
}'''
# static-only cache split via path filter (SQL-style % wildcard attempt)
Q_STATIC = '''query($z: string, $from: Time, $to: Time) {
 viewer { zones(filter: {zoneTag: $z}) {
   st: httpRequestsAdaptiveGroups(limit: 100,
     filter: {datetime_geq: $from, datetime_leq: $to, clientRequestPath_like: "/_next/static%"}) {
     count dimensions { cacheStatus } }
 } }
}'''

r = run('q-504-ua', Q_UA, {'z': zid, 'from': '2026-11-24T00:00:00Z', 'to': NOW})
if r:
    for g in r.get('ua') or []: print('  %4d  %s' % (g['count'], (g['dimensions']['userAgent'] or '')[:90]))
r = run('q-504-colo', Q_COLO, {'z': zid, 'from': '2026-11-24T00:00:00Z', 'to': NOW})
if r:
    for g in r.get('co') or []: print('  %4d  colo=%s' % (g['count'], g['dimensions']['coloCode']))

r = run('q-static-cache-full', Q_STATIC, {'z': zid, 'from': '2026-11-28T00:00:00Z', 'to': NOW})
if r:
    tot = sum(g['count'] for g in r.get('st') or [])
    print('  static-only (11-28 -> now) total=%d' % tot)
    for g in r.get('st') or []:
        print('  %13s %5d %5.1f%%' % (g['dimensions']['cacheStatus'], g['count'], 100.0*g['count']/max(tot,1)))
r = run('q-static-cache-baseline', Q_STATIC, {'z': zid, 'from': '2026-11-24T00:00:00Z', 'to': '2026-11-27T00:00:00Z'})
if r:
    tot = sum(g['count'] for g in r.get('st') or [])
    print('  static-only (11-24~26 baseline) total=%d' % tot)
    for g in r.get('st') or []:
        print('  %13s %5d %5.1f%%' % (g['dimensions']['cacheStatus'], g['count'], 100.0*g['count']/max(tot,1)))
