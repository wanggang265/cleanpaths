#!/usr/bin/env python3
"""Step A2: schema-level introspection of type names (read-only)."""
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

st, it = gql('{ __schema { queryType { name } types { name kind } } }')
names = []
if it.get('data') and it['data'].get('__schema'):
    names = [t['name'] for t in it['data']['__schema']['types'] if t['name']]
hits = sorted(n for n in names if 'httpRequests' in n or 'firewallEvents' in n)
out = {'status': st, 'has_schema': bool(it.get('data')), 'errors': it.get('errors'), 'total_types': len(names), 'matching_types': hits}
print(json.dumps(out, indent=1))
