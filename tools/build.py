# 원고 한 벌(content/hassabis.json)을 앱에 넣는다. 넣기 전에 칸 검사를 통과해야 한다.
import json, subprocess, sys
r = subprocess.run([sys.executable, 'tools/check_cells.py', 'content/hassabis.json'], capture_output=True, text=True)
print(r.stdout.strip().splitlines()[-1])
if r.returncode: print(r.stdout); sys.exit('칸 검사 오류가 있어 앱을 만들지 않았다.')
d = json.load(open('content/hassabis.json', encoding='utf-8'))
t = open('src/template.html', encoding='utf-8').read()
html = t.replace('/*CONTENT*/null', json.dumps(d, ensure_ascii=False).replace('</', '<\\/'))
ros = json.load(open('content/roster.json', encoding='utf-8'))
html = html.replace('/*ROSTER*/null', json.dumps(ros, ensure_ascii=False).replace('</', '<\\/'))
open('public/index.html', 'w', encoding='utf-8').write(html)
print('public/index.html', len(html))
