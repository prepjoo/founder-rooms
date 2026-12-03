# 창업자 원고(content/*.json, 창업자마다 한 벌)를 앱에 넣는다. 넣기 전에 칸 검사를 통과해야 한다.
import json, subprocess, sys
import glob
FILES = sorted(f for f in glob.glob('content/*.json') if not f.endswith('roster.json'))
r = subprocess.run([sys.executable, 'tools/check_cells.py', *FILES], capture_output=True, text=True)
print(r.stdout.strip().splitlines()[-1])
if r.returncode: print(r.stdout); sys.exit('칸 검사 오류가 있어 앱을 만들지 않았다.')
d = {}
for f in FILES:
    x = json.load(open(f, encoding='utf-8')); d[x['id']] = x
t = open('src/template.html', encoding='utf-8').read()
html = t.replace('/*CONTENT*/null', json.dumps(d, ensure_ascii=False).replace('</', '<\\/'))
ros = json.load(open('content/roster.json', encoding='utf-8'))
html = html.replace('/*ROSTER*/null', json.dumps(ros, ensure_ascii=False).replace('</', '<\\/'))
open('public/index.html', 'w', encoding='utf-8').write(html)
print('public/index.html', len(html))
