#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GitHub Git Data API 兜底部署（github.com 不可达时）"""
import os, json, base64, time, urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
cred = open(os.path.expanduser('~/.git-credentials'), encoding='utf-8').read().strip().split('\n')[0].rstrip('/')
tok = cred.split('@')[0].split('://')[-1].split(':')[-1]
API = 'https://api.github.com/repos/andre4life/fashang-neican'

def req(method, path, payload=None):
    data = json.dumps(payload).encode('utf-8') if payload is not None else None
    r = urllib.request.Request(API + path, data=data, method=method,
        headers={'Authorization': 'Bearer ' + tok, 'Accept': 'application/vnd.github+json',
                 'Content-Type': 'application/json', 'User-Agent': 'WB'})
    with urllib.request.urlopen(r, timeout=40) as resp:
        return json.load(resp)

ref = req('GET', '/git/ref/heads/main')
base_sha = ref['object']['sha']
base_commit = req('GET', '/git/commits/' + base_sha)
base_tree = base_commit['tree']['sha']
print('base', base_sha[:10], base_tree[:10])

files = ['data.json', 'archive.html', 'index.html', 'fs_2026-12-23.html', 'content_bank.json']
tree_entries = []
for fn in files:
    content = open(os.path.join(BASE, fn), 'rb').read()
    b64 = base64.b64encode(content).decode('ascii')
    sha = None
    for attempt in range(4):
        try:
            blob = req('POST', '/git/blobs', {'content': b64, 'encoding': 'base64'})
            sha = blob['sha']
            break
        except Exception as e:
            print('  blob retry', fn, attempt + 1, str(e)[:80])
            time.sleep(2)
    if not sha:
        raise RuntimeError('blob failed: ' + fn)
    tree_entries.append({'path': fn, 'mode': '100644', 'type': 'blob', 'sha': sha})
    print('  blob', fn, len(content), sha[:10])

tree = req('POST', '/git/trees', {'base_tree': base_tree, 'tree': tree_entries})
print('tree', tree['sha'][:10])
commit = req('POST', '/git/commits', {
    'message': 'auto: 2026-12-23', 'tree': tree['sha'], 'parents': [base_sha]})
print('commit', commit['sha'][:10])
res = req('PATCH', '/git/refs/heads/main', {'sha': commit['sha'], 'force': False})
print('ref updated', res['object']['sha'][:10])
