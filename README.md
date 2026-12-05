# BALANCE 3 · 창업자처럼 말하기

**주소: https://founder-rooms.vercel.app/**

『삼장법사에게 배우는 AI시대 말하기의 기술』(초급 확장본, 창업자 7명)과 짝인 웹앱이에요. 방마다 책과 똑같은 여섯 단계(읽기 → 찾기 → 견주기 → 달기 → 말하기 → 남기기)를 걸어요.

- 서버, 로그인, 가입이 없는 정적 웹(HTML·CSS·JS)이에요.
- 기록은 각자 브라우저의 localStorage에만 남아요(방마다 키 `<id>-room-v1`). 녹음은 서버로 보내지 않고, 화면을 닫으면 사라져요.
- 방은 10개예요. 책에 나오는 7명(허사비스·다이슨·최종건 / 정주영·슬랫 / 이병철·안도)과 앱에만 있는 3명(살 칸·퍼킨스·구인회). 방은 정기적으로 더해요.
- 책의 방은 이야기(여덟 장면), ‘읽기 전에’ 질문, ‘한 걸음 더’, 책 쪽 번호가 책과 같아요.
- ‘읽을거리’에 책의 서문(왜 이 시리즈인가·말하기·삼지작법·세 저울·창업자)과 삼장법사 이야기, ‘책과 앱 함께 쓰는 법’이 있어요.

## 주소

| 주소 | 화면 |
| --- | --- |
| `/` | 창업자 지도. 책 남기기 쪽의 QR이 여기로 와요 |
| `/?f=<id>` | 그 창업자의 방으로 바로. id: hassabis, dyson, choi, khan, chung, slat, perkins, leebc, ando, koo |
| `/#read` `#find` `#compare` `#weigh` `#speak` `#keep` | 방의 여섯 단계 |
| `/#lib` `/#lib/<id>` | 읽을거리. id: series, speaking, samji, scales, founders, monk, together |
| `&lv=m` | 중급으로 열기 |
| `/#guide` | 길잡이 화면(부모·교사·멘토용, 곱셈 잠금) |

## 책과 맞추기

책 원고가 바뀌면 책 쪽 작업 폴더에서 `sync_app.py`를 돌려요. 이야기·읽기 전 질문·쪽 번호(`content/<id>.json`의 `book`), 명단(`roster.json`), 읽을거리(`reading.json`)를 책에서 그대로 가져와요. 읽을거리 글은 손으로 고치지 않아요.

## 원고 고치기 (책과 앱이 같은 원고)

1. `content/<id>.json`을 고쳐요(창업자마다 한 벌). 명단은 `content/roster.json`이에요.
2. `python3 tools/build.py` → 칸 검사(`tools/check_cells.py`)를 통과해야 `public/index.html`이 만들어져요.
3. 화면을 고칠 때는 `src/template.html`을 고친 뒤 같은 명령을 돌려요.

칸 검사 규칙은 프로젝트 문서 「삼지작법 원고 칸 검사 지침」에 있어요.

## 배포 (Vercel)

1. Vercel에서 **Add New → Project → 이 저장소 Import**
2. Framework Preset `Other`, Output Directory `public` (`vercel.json`에 이미 들어 있어요)
3. 그다음부터는 main에 올리면 배포돼요.
