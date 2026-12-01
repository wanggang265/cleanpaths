#!/usr/bin/env python3
"""Step A4: introspect exact dimension/filter types for the two datasets (read-only)."""
import json, urllib.request, urllib.error

TOKEN = open('/home/ubuntu/.cloudflare/api-token').read().strip()
HDR = {'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'}

def gql(query, variables=None):
    body = json.dumps({'query': query, 'variables': variables or {}}).encode()
    req = urllib.request.Request('https://api.cloudflare.com/client/v4/graphql', data=body, headers=HDR, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        try: body = json.loads(e.read())
        except Exception: body = {}
        return e.code, body

q = '''{
 hD: __type(name: "httpRequestsAdaptiveGroupsDimensions") { fields { name } }
 hF: __type(name: "httpRequestsAdaptiveGroupsFilter_InputObject") { inputFields { name type { name kind ofType { name } } } }
 fD: __type(name: "firewallEventsAdaptiveGroupsDimensions") { fields { name } }
 fF: __type(name: "firewallEventsAdaptiveGroupsFilter_InputObject") { inputFields { name } }
}'''
st, it = gql(q)
d = it.get('data') or {}
def fmt(t):
    if not t: return None
    for k in ('name','kind'):
        if t.get(k) and t[k] not in ('NON_NULL','LIST'): return t[k]
    return (t.get('ofType') or {}).get('name') or (t.get('ofType') or {}).get('kind')
out = {
 'status': st,
 'errors': it.get('errors'),
 'http_dims': sorted(f['name'] for f in (d.get('hD') or {}).get('fields') or []),
 'http_filter': {f['name']: fmt(f['type']) for f in (d.get('hF') or {}).get('inputFields') or []},
 'fw_dims': sorted(f['name'] for f in (d.get('fD') or {}).get('fields') or []),
 'fw_filter': sorted(f['name'] for f in (d.get('fF') or {}).get('inputFields') or []),
}
print(json.dumps(out, indent=1))
