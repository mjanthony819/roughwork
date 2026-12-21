import base64, json, subprocess, urllib.request, urllib.error

TOKEN = open('/tmp/ghtok').read().strip()
OWNER, REPO = 'mjanthony819', 'roughwork'
API = 'https://api.github.com'


def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header('Authorization', 'Bearer ' + TOKEN)
    req.add_header('Accept', 'application/vnd.github+json')
    req.add_header('X-GitHub-Api-Version', '2022-11-28')
    if data:
        req.add_header('Content-Type', 'application/json')
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode() or '{}')


# GitHub refuses blob writes on a repo with no commits: seed it with one file first.
parents = []
try:
    ref = call('GET', f'/repos/{OWNER}/{REPO}/git/ref/heads/main')
    parents = [ref['object']['sha']]
except urllib.error.HTTPError:
    call('PUT', f'/repos/{OWNER}/{REPO}/contents/README.md',
         {'message': 'init', 'content': base64.b64encode(b'# roughwork\n').decode()})
    print('seeded initial commit')
    ref = call('GET', f'/repos/{OWNER}/{REPO}/git/ref/heads/main')
    parents = [ref['object']['sha']]

files = subprocess.check_output(['git', 'ls-files']).decode().split()
print('files:', len(files))

tree = []
for f in files:
    raw = open(f, 'rb').read()
    blob = call('POST', f'/repos/{OWNER}/{REPO}/git/blobs',
                {'content': base64.b64encode(raw).decode(), 'encoding': 'base64'})
    tree.append({'path': f, 'mode': '100755' if f.endswith('.py') else '100644',
                 'type': 'blob', 'sha': blob['sha']})
print('blobs done:', len(tree))

new_tree = call('POST', f'/repos/{OWNER}/{REPO}/git/trees', {'tree': tree})
commit = call('POST', f'/repos/{OWNER}/{REPO}/git/commits',
              {'message': 'roughwork: CAT drill app - 180 questions, 21 lessons, mental maths drill',
               'tree': new_tree['sha'], 'parents': parents})
call('PATCH', f'/repos/{OWNER}/{REPO}/git/refs/heads/main', {'sha': commit['sha'], 'force': True})
print('commit', commit['sha'][:10])

try:
    p = call('POST', f'/repos/{OWNER}/{REPO}/pages', {'source': {'branch': 'main', 'path': '/'}})
    print('pages:', p.get('status'), p.get('html_url'))
except urllib.error.HTTPError as e:
    print('pages:', e.code, e.read().decode()[:200])
