#!/usr/bin/env python3
"""Step A5: dump all schema type names matching requests/firewall keywords (read-only)."""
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

st, it = gql('{ __schema { types { name kind } } }')
tnames = [t['name'] for t in it['data']['__schema']['types']] if it.get('data') else []
def match(*kws):
    return sorted(n for n in tnames if any(k.lower() in n.lower() for k in kws))
out = {
 'requests_types': match('Requests'),
 'firewall_types': match('Firewall'),
 'bot_types': match('bot'),
}
# keep it bounded
out['requests_types'] = out['requests_types'][:40]
out['firewall_types'] = out['firewall_types'][:40]
out['bot_types'] = out['bot_types'][:30]
print(json.dumps(out, indent=1))
