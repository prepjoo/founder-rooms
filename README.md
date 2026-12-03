# 창업자의 방 · 삼지작법, 말잘러 삼장법사의 생존논리

**주소: https://founder-rooms.vercel.app/**

『인공지능 시대의 표현력 ① 내 아이디어 말하기』(가칭)와 짝인 웹앱이에요. 책에 나오는 창업자마다 방이 하나씩 있고, 방에서 네 칸 조립 → 저울 → 30초 말하기 → 경험카드를 해요.

- 서버, 로그인, 가입이 없는 정적 웹(HTML·CSS·JS)이에요.
- 기록은 각자 브라우저의 localStorage에만 남아요(키 `hassabis-room-v1`). 녹음은 서버로 보내지 않고, 화면을 닫으면 사라져요.
- 지금은 1부 첫 창업자(데미스 허사비스)의 방만 열려 있어요.

## 주소

| 주소 | 화면 |
| --- | --- |
| `/` | 홈: 창업자의 방 지도 (초급 30명) |
- 책 4쪽 QR: https://founder-rooms.vercel.app/ (창업자의 방 지도). 방으로 바로 가는 주소 `?f=hassabis`, `?f=chung`, `?f=leebc` 도 쓸 수 있다. 중급은 `&lv=m`.
| `/?f=hassabis&lv=m` | 책 QR(중급) |
| `/#guide` | 길잡이 화면(부모·교사·멘토용, 곱셈 잠금) |

## 원고 고치기 (책과 앱이 같은 원고)

1. `content/hassabis.json`만 고쳐요. 명단은 `content/roster.json`이에요.
2. `python3 tools/build.py` → 칸 검사(`tools/check_cells.py`)를 통과해야 `public/index.html`이 만들어져요.
3. 화면을 고칠 때는 `src/template.html`을 고친 뒤 같은 명령을 돌려요.

칸 검사 규칙은 프로젝트 문서 「삼지작법 원고 칸 검사 지침」에 있어요.

## 배포 (Vercel)

1. Vercel에서 **Add New → Project → 이 저장소 Import**
2. Framework Preset `Other`, Output Directory `public` (`vercel.json`에 이미 들어 있어요)
3. 그다음부터는 main에 올리면 배포돼요.
