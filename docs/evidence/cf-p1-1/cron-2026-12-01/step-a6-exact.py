#!/usr/bin/env python3
"""Step A6: exact-match the target dataset types incl. Zone-prefixed variants (read-only)."""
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

st, it = gql('{ __schema { types { name } } }')
tnames = [t['name'] for t in it['data']['__schema']['types']] if it.get('data') else []
exact = [n for n in tnames if ('HttpRequestsAdaptiveGroups' in n or 'FirewallEventsAdaptive' in n or 'HttpRequests1dGroups' in n)]
zone_named = [n for n in tnames if n.startswith('Zone')]
out = {'target_type_names': sorted(set(exact)), 'zone_prefix_count': len(zone_named), 'zone_prefix_sample': sorted(zone_named)[:50]}
print(json.dumps(out, indent=1))
