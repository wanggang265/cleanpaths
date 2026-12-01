#!/usr/bin/env python3
"""Step A7: introspect Zone-prefixed dims+filters for both datasets (read-only)."""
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
 hD: __type(name: "ZoneHttpRequestsAdaptiveGroupsDimensions") { fields { name } }
 hF: __type(name: "ZoneHttpRequestsAdaptiveGroupsFilter_InputObject") { inputFields { name type { name kind ofType { name } } } }
 fD: __type(name: "ZoneFirewallEventsAdaptiveGroupsDimensions") { fields { name } }
 fF: __type(name: "ZoneFirewallEventsAdaptiveGroupsFilter_InputObject") { inputFields { name type { name kind ofType { name } } } }
}'''
st, it = gql(q)
d = it.get('data') or {}
def fmt(t):
    if not t: return None
    n = t.get('name') or t.get('kind')
    if n in ('NON_NULL', 'LIST'):
        o = t.get('ofType') or {}
        return o.get('name') or o.get('kind')
    return n
out = {
 'status': st,
 'errors': it.get('errors'),
 'http_dims': sorted(f['name'] for f in (d.get('hD') or {}).get('fields') or []),
 'http_filter': {f['name']: fmt(f['type']) for f in (d.get('hF') or {}).get('inputFields') or []},
 'fw_dims': sorted(f['name'] for f in (d.get('fD') or {}).get('fields') or []),
 'fw_filter': {f['name']: fmt(f['type']) for f in (d.get('fF') or {}).get('inputFields') or []},
}
print(json.dumps(out, indent=1))
