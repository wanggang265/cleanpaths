#!/usr/bin/env python3
"""12-01 checkpoint Step A: token verify + zid + schema introspection (read-only)."""
import json, urllib.request, urllib.error, sys

TOKEN = open('/home/ubuntu/.cloudflare/api-token').read().strip()
HDR = {'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'}
API = 'https://api.cloudflare.com/client/v4'

def api_get(path):
    req = urllib.request.Request(API + path, headers=HDR)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: body = json.loads(e.read())
        except Exception: body = {}
        return e.code, body

def gql(query, variables=None):
    body = json.dumps({'query': query, 'variables': variables or {}}).encode()
    req = urllib.request.Request(API + '/graphql', data=body, headers=HDR, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: body = json.loads(e.read())
        except Exception: body = {}
        return e.code, body

out = {}

# 1) token verify
st, v = api_get('/user/tokens/verify')
out['token_verify'] = {'status': st, 'id_prefix': (v.get('result') or {}).get('id', '')[:8] if v.get('result') else None, 'errors': v.get('errors')}

# 2) zone id
st, z = api_get('/zones?name=cleanpaths.io')
zid = ''
if st == 200 and z.get('result'):
    zid = z['result'][0]['id']
out['zone'] = {'status': st, 'zid_prefix': zid[:8], 'name': (z.get('result') or [{}])[0].get('name') if z.get('result') else None}

# 3) introspection: httpRequestsAdaptiveGroups dimensions + filter field types
intro = '''
{ a: __type(name: "httpRequestsAdaptiveGroups_Dimensions") { fields { name } }
  b: __type(name: "httpRequestsAdaptiveGroups_Filter") { inputFields { name type { name kind ofType { name } } } }
  c: __type(name: "firewallEventsAdaptiveGroups_Dimensions") { fields { name } }
  d: __type(name: "firewallEventsAdaptiveGroups_Filter") { inputFields { name } }
}'''
st, it = gql(intro)
out['introspection_status'] = st
if it.get('errors'):
    out['introspection_errors'] = it['errors'][:3]
d = it.get('data') or {}
out['http_dims'] = sorted(f['name'] for f in (d.get('a') or {}).get('fields') or []) if d.get('a') else None
bf = d.get('b') or {}
out['http_filter_sample'] = {f['name']: (f.get('type') or {}).get('name') or (f.get('type') or {}).get('kind') for f in bf.get('inputFields') or []} if bf else None
out['fw_dims'] = sorted(f['name'] for f in (d.get('c') or {}).get('fields') or []) if d.get('c') else None
out['fw_filter'] = sorted(f['name'] for f in (d.get('d') or {}).get('inputFields') or []) if d.get('d') else None

# also check the group type for limit arg shape (avg/sum quantiles availability) — not needed, skip
print(json.dumps(out, indent=1, ensure_ascii=False))
