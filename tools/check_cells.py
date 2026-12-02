"""삼지작법 칸 검사기.

원칙: 한 칸은 한 질문에만 답한다. 다른 질문에 답하는 문장은 그 질문의 칸으로 옮긴다.
쓰기:  python3 tools/check_cells.py content/hassabis.json
       python3 tools/check_cells.py --test      (지난 실수를 다시 잡는지 확인)
오류가 하나라도 있으면 종료 코드 1. 경고는 사람이 읽고 판단한다.
"""
import json, re, sys

CELLS = {
    'PREP': ['결론(주장)', '근거', '증명(사례)', '결론(다시 주장)'],
    'CRIB': ['문제 상황', '손실 근거', '결론(아이디어)', '이익 근거'],
    'AHWA': ['결론(행동 제안)', '이유', '방법', '결론(행동 요청)'],
}
QUESTION = {
    'PREP': ['그래서 무엇을 주장하나?', '왜 그런가?', '정말 그런가? 보여 줘.', '그래서 결국 무엇을 주장하나?'],
    'CRIB': ['지금 무엇이 불편한가?', '그대로 두면 누가 무엇을 잃나?', '그래서 무엇을 하자는 건가?', '그렇게 하면 누가 무엇을 얻나?'],
    'AHWA': ['나에게 무엇을 하라는 건가?', '왜 해야 하나?', '어떻게 하면 되나?', '언제, 무엇부터 해 달라는 건가?'],
}
REASON = re.compile(r'때문|왜냐하면|니까[ .,]|(?<!그러)므로|덕분')
HEDGE = re.compile(r'다만|하지만|그러나|아직|가설|확실하지')
ACTION = re.compile(r'하자|보자|묻자|물어보|물어봐|확인하며|넓혀요|확인(해요|한다|하자|해)|검증(한다|하자|해요)|세어 보|해 봐요|알아보자|부탁하자')
CONTRAST = re.compile(r'말고|대신|보다는|버린|고르지 않')
META = re.compile(r'(까닭|근거|증명|주장|이유|사례)(이다|이에요|예요|입니다|도 |는 |은 |가 |를 )')
PROPOSE = re.compile(r'자[.]?$|해야|하겠|합시다|만들자|열자')
REQUEST = re.compile(r'주세요|줄래|부탁|하자|해 주|달라')
LOSS = re.compile(r'잃|놓치|못 |못하|어렵|줄어|늦|빼앗')
NUM = re.compile(r'\d[\d,.]*')


def plain(t):
    return re.sub(r'<[^>]+>', '', t)


def sentences(t):
    return [s for s in re.split(r'(?<=[.?!])\s+', plain(t).strip()) if s]


def check(form, cells, story_text='', added=(), name=''):
    errs, warns = [], []
    E = lambda i, msg: errs.append(f'{name} [{CELLS[form][i]}] {msg}')
    W = lambda i, msg: warns.append(f'{name} [{CELLS[form][i]}] {msg}')
    story_nums = {n.replace(',', '') for n in NUM.findall(story_text)}
    tagged = {a['text'] for a in added if a.get('scale') and a.get('why')}
    for i, c in enumerate(cells):
        p = plain(c)
        ss = sentences(c)
        # 모든 칸 공통
        if META.search(p):
            E(i, '문장이 자기 칸 이름을 말한다("…도 까닭이다" 같은 꼴). 까닭이면 까닭만 쓴다.')
        for n in NUM.findall(p):
            if story_text and n.replace(',', '').rstrip('.') not in story_nums:
                E(i, f'숫자 {n}이 이야기에 없다. 이야기에 있는 숫자만 쓴다.')
        for u in re.findall(r'<u>(.*?)</u>', c):
            if story_text and u not in tagged:
                E(i, f'밑줄 "{u}"에 어느 저울에서 나왔는지(scale)와 까닭(why)이 없다.')
        # 칸별
        if form == 'PREP':
            if i in (0, 3):
                if REASON.search(p): E(i, '까닭(때문·왜냐하면)이 들어 있다. 근거 칸으로 옮긴다.')
                if HEDGE.search(p): E(i, '평가·단서(다만·아직·가설)가 들어 있다. 주장의 범위를 좁히려면 주장 문장 자체를 고친다.')
                if ACTION.search(p): E(i, '할 일(확인하자·물어보자)이 들어 있다. 프렙의 결론은 주장이지 행동 계획이 아니다.')
                if CONTRAST.search(p): E(i, '고른 것과 버린 것을 견준다. 이것은 "왜 이걸 골랐지?"(고르라 저울)에 대한 답이므로 근거 칸에 까닭으로 쓴다.')
                if NUM.search(p): W(i, '숫자가 있다. 주장 내용의 숫자(“10분 늘리자”)는 괜찮지만, 주장을 받치는 사실로 쓰였다면 증명 칸으로 옮긴다.')
                if len(ss) > 1: W(i, f'문장이 {len(ss)}개다. 결론은 한 문장이 원칙이다.')
            if i == 1:
                if ACTION.search(p): E(i, '할 일이 들어 있다. 근거는 "왜"에만 답한다.')
                if '해야' in p: W(i, '"해야"가 있다. 주장이 근거 칸에 들어오지 않았는지 본다.')
            if i == 2:
                if REASON.search(p): E(i, '까닭이 들어 있다. 증명은 사실만 보인다.')
                if not NUM.search(p) and '‘' not in p and '“' not in p: W(i, '숫자나 구체적 사례가 보이지 않는다.')
            if i == 3:
                w0 = set(re.findall(r'[가-힣]{2,}', plain(cells[0])))
                w3 = set(re.findall(r'[가-힣]{2,}', p))
                if not (w0 & w3): W(i, '첫 결론과 겹치는 말이 없다. 다시 주장이 맞는지 본다.')
        if form == 'CRIB':
            if i == 0 and PROPOSE.search(p): E(i, '제안이 들어 있다. 문제 상황은 지금 벌어지는 일만 쓴다.')
            if i == 1 and not LOSS.search(p): W(i, '누가 무엇을 잃는지가 보이지 않는다.')
            if i == 2 and not PROPOSE.search(p): W(i, '무엇을 하자는 제안 꼴이 아니다.')
            if i == 3 and ACTION.search(p): E(i, '할 일이 들어 있다. 이익 근거는 "누가 무엇을 얻나"에만 답한다. 행동은 아하의 방법·요청 칸의 일이다.')
            if i == 3 and REASON.search(p) is None and '얻' not in p and '수 있' not in p: W(i, '얻는 것이 분명하지 않다.')
        if form == 'AHWA':
            if i == 0 and not PROPOSE.search(p): W(i, '행동 제안 꼴이 아니다.')
            if i == 1 and ACTION.search(p): E(i, '할 일이 들어 있다. 이유 칸은 "왜"에만 답한다.')
            if i == 3 and not REQUEST.search(p): W(i, '요청(언제, 누가, 무엇을)이 보이지 않는다.')
    return errs, warns


def check_file(fn):
    d = json.load(open(fn, encoding='utf-8'))
    allE, allW = [], []
    for lv in ('elem', 'ms'):
        if lv not in d: continue
        b = d[lv]
        story = ' '.join(s['text'] for s in b['story'])
        e, w = check(d['form'], b['cells'], story, b.get('added', []), f"{d['id']}/{lv}")
        allE += e; allW += w
        for blk in b.get('blocks', []):
            e, w = check(d['form'], [blk['right'] if j == blk['cell'] else '그래서 그렇다' for j in range(4)], story, [], f"{d['id']}/{lv}/블록")
            allE += [x for x in e if CELLS[d['form']][blk['cell']] in x]
    return allE, allW


REGRESS = [  # 지난 실수. 검사기가 이것을 다시 잡지 못하면 실패다.
    ('PREP', ['인공지능은 게임으로 먼저 훈련해야 한다. 실제 문제로 바로 시작하는 길은 버렸다. 실패해도 피해가 없는 곳에서 먼저 시험해야 하기 때문이다.',
              '게임은 점수가 분명해 진전을 바로 잴 수 있다.', '알파고는 이세돌 9단을 4 대 1로 이겼다.',
              '그러므로 게임으로 먼저 훈련해야 한다. 다만 과학에서도 통한다는 것은 아직 가설이다. 과학 문제 하나로 검증한다.'], [0, 3]),
    ('PREP', ['인공지능은 실제 문제로 바로 시작하지 말고, 게임으로 먼저 훈련해야 한다.',
              '게임은 점수가 분명하다. 실패해도 피해가 없다는 점도 까닭이다.', '알파고는 이세돌 9단을 4 대 1로 이겼다.',
              '그러므로 게임으로 먼저 훈련해야 한다.'], [0, 1]),
    ('CRIB', ['기숙사마다 명부가 따로 있다.', '다른 기숙사 학생을 알기 어렵다.', '온라인 명부를 직접 만들자.',
              '한곳에서 누구든 찾는다. 먼저 친구 열 명에게 정말 불편한지 물어봐요.'], [3]),
]

if __name__ == '__main__':
    if '--test' in sys.argv:
        ok = True
        for form, cells, must in REGRESS:
            e, _ = check(form, cells, name='회귀')
            hit = {CELLS[form].index(re.search(r'\[(.*?)\]', x).group(1)) for x in e}
            miss = set(must) - hit
            print(('통과' if not miss else '실패'), form, '잡아야 할 칸', [CELLS[form][i] for i in must], '잡은 칸', sorted(CELLS[form][i] for i in hit))
            ok &= not miss
        sys.exit(0 if ok else 1)
    E, W = [], []
    for fn in sys.argv[1:]:
        e, w = check_file(fn); E += e; W += w
    for x in E: print('오류', x)
    for x in W: print('경고', x)
    print(f'오류 {len(E)}개, 경고 {len(W)}개')
    sys.exit(1 if E else 0)
