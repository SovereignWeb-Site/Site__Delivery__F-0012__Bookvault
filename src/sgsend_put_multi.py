#!/usr/bin/env python3
"""Upload a file to SG/Send as an encrypted transfer, using the multipart (presigned) route for files the
single upload refuses (HTTP 413). Same encryption as sgsend_put.py (Site__Sport__Padel__Richard f3545f4,
by richard.b): PBKDF2-HMAC-SHA256(token, b'sgraph-send-v1', 600000) key, AES-GCM, SGMETA header with the filename.
The token is read from stdin (never argv). Needs SG_SEND_ACCESS_TOKEN in the environment.
  echo TOKEN | python3 -I sgsend_put_multi.py FILE
cl-8.services.bookvault@dinis, 10 Dec 2026."""
import hashlib, json, os, secrets, struct, sys, urllib.request
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
API = 'https://dev.send.sgraph.ai'
H = {'x-sgraph-access-token': os.environ['SG_SEND_ACCESS_TOKEN']}
def call(path, body=None):
    req = urllib.request.Request(API + path, data=json.dumps(body or {}).encode(), method='POST', headers={**H, 'Content-Type': 'application/json'})
    try: return json.loads(urllib.request.urlopen(req, timeout=600).read() or b'{}')
    except urllib.error.HTTPError as e: sys.exit(f'{path}: {e.code} {e.read()[:300]!r}')
token = sys.stdin.readline().strip(); path = sys.argv[1]
tid = hashlib.sha256(token.encode()).hexdigest()[:12]
meta = json.dumps({'filename': os.path.basename(path)}).encode()
plain = b'SGMETA' + struct.pack('>I', len(meta)) + meta + open(path, 'rb').read()
key = hashlib.pbkdf2_hmac('sha256', token.encode(), b'sgraph-send-v1', 600000, 32)
iv = secrets.token_bytes(12); payload = iv + AESGCM(key).encrypt(iv, plain, None)
call('/api/transfers/create', {'file_size_bytes': len(payload), 'content_type_hint': 'application/octet-stream', 'transfer_id': tid})
init = call('/api/presigned/initiate', {'transfer_id': tid})
urls = init['part_urls']; n = len(urls); size = -(-len(payload) // n); parts = []
for p in urls:
    i = p['part_number']; chunk = payload[(i - 1) * size: i * size]
    r = urllib.request.urlopen(urllib.request.Request(p['upload_url'], data=chunk, method='PUT'), timeout=600)
    parts.append({'part_number': i, 'etag': r.headers['ETag']})
print('parts', n, 'part size', size, file=sys.stderr)
print(json.dumps(call('/api/presigned/complete', {'transfer_id': tid, 'upload_id': init['upload_id'], 'parts': parts}))[:300], file=sys.stderr)
print(json.dumps(call(f'/api/transfers/complete/{tid}'))[:300], file=sys.stderr)
print('transfer id', tid)
