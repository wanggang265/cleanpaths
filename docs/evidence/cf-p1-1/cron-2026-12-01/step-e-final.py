#!/usr/bin/env python3
"""Step E: 504-on-/api check + zid redaction in evidence files."""
import json, glob, urllib.request, urllib.error, re, os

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

Q = '''query($z: string, $from: Time, $to: Time, $pre: string) {
 viewer { zones(filter: {zoneTag: $z}) {
   g: httpRequestsAdaptiveGroups(limit: 1,
     filter: {datetime_geq: $from, datetime_leq: $to, edgeResponseStatus: 504, clientRequestPath_like: $pre}) {
     count }
 } }
}'''

for name, pre, frm in [('q-504-api', '/api%', '2026-11-24T00:00:00Z'),
                       ('q-504-staticpath', '/_next/static%', '2026-11-24T00:00:00Z')]:
    st, resp = gql(Q, {'z': zid, 'from': frm, 'to': '2026-12-01T01:33:29Z', 'pre': pre})
    with open('/home/ubuntu/projects/cleanpaths/docs/evidence/cf-p1-1/cron-2026-12-01/%s.json' % name, 'w') as f:
        json.dump({'status': st, 'query': Q, 'variables': {'from': frm, 'to': '2026-12-01T01:33:29Z', 'pre': pre}, 'response': resp}, f, indent=1)
    if resp.get('errors'):
        print(name, 'ERR', json.dumps(resp['errors'][0])[:150])
    else:
        z = ((resp['data']['viewer']['zones'] or [{}])[0])
        print(name, 'count =', (z.get('g') or [{}])[0].get('count', 0))

# redact full zid + any bearer remnants in evidence dir
EV = '/home/ubuntu/projects/cleanpaths/docs/evidence/cf-p1-1/cron-2026-12-01/'
n = 0
for p in glob.glob(EV + '*'):
    if not os.path.isfile(p): continue
    with open(p) as f: s = f.read()
    s2 = re.sub(r'[0-9a-f]{32}', lambda m: m.group(0)[:8] + '…' if m.group(0) == zid else m.group(0), s)
    # never allow token value; scan for suspicious long hex that equals token? token format unknown-ish; check 'Bearer ' absence
    if 'Bearer ' in s2:
        print('WARNING bearer string in', p)
    if s2 != s:
        with open(p, 'w') as f: f.write(s2)
        n += 1
print('redacted files:', n)
