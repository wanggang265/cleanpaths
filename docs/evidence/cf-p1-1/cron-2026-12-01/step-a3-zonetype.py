#!/usr/bin/env python3
"""Step A3: find actual dimension/filter type names under viewer.zones (read-only)."""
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

# 1) introspect Zone type: what zones (viewer.zones) returns
st, it = gql('{ __type(name: "Zone") { fields { name type { name kind ofType { name } } } } }')
zone_fields = None
if it.get('data') and it['data'].get('__type'):
    zone_fields = {f['name']: (f['type'] or {}).get('name') or (f['type'] or {}).get('kind') or ((f['type'] or {}).get('ofType') or {}).get('name') for f in it['data']['__type']['fields']}

# 2) list types matching Group/Dim
st2, it2 = gql('{ __schema { types { name kind } } }')
tnames = [t['name'] for t in it2['data']['__schema']['types']] if it2.get('data') else []
dimtypes = sorted(n for n in tnames if 'Adaptive' in n or 'adaptive' in n)

out = {'zone_type_status': st, 'zone_http_fields': {k: v for k, v in (zone_fields or {}).items() if 'http' in k.lower() or 'firewall' in k.lower() or 'bot' in k.lower()},
       'schema_status': st2, 'adaptive_types': dimtypes[:60]}
print(json.dumps(out, indent=1))
