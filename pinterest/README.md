# 핀터레스트 보드 데모 (백엔드-온리 · 로컬 · SDD)

> 강의 데모용 **가상** 핀터레스트 보드 클론. 실 이미지·계정 없음.
> 화면 캡쳐(보드 페이지)에서 출발해 **백엔드만 로컬로** SDD 방식으로 클론한다.
> `auth` 형제 데모와 같은 SDD 스캐폴드(00_sources→05_operate + 99_toolchain)를 따른다.

## 실행
```bash
pip install -r requirements.txt
python3 -m compileall -q server                              # build
python3 proof/run_proof.py                                   # proof → 13/13 PASS
python3 sdd/99_toolchain/01_automation/run_ui_parity.py      # verify_dev (UI parity 1/1)
```

## 무엇을 클론했나
| 백엔드 핵심 | 모듈 | AC |
| --- | --- | --- |
| 핀 생성 + 종횡비 표시 높이 | `server/contexts/pins/pin.py` | AC-1 |
| **masonry 열 균형 배치(결정적 알고리즘)** | `server/contexts/pins/masonry.py` | AC-2 |
| 저장(repin) 멱등 + 저장 수 집계 + 최신순 | `server/contexts/pins/repin.py` | AC-3·4·5 |
| board masonry 화면(스냅샷 parity) | `server/contexts/pins/screens.py` | AC-6 |
| 홈 피드(기존 흐름, 회귀 surface) | `server/contexts/pins/feed.py` | 회귀 |

## SDD 트레일
- `sdd/00_sources` 요구사항 원문 → `01_planning` EARS 명세 → `02_plan` todos
- `03_build` 구현 요약 → `04_verify` 회귀 4분면 + proof 증거 → `05_operate` 배포 상태(미수행)

## 환경 경계 (정직)
실 강의 데모의 Playwright exactness·compose 부팅·CI 배포는 브라우저/Docker/CI를 요구한다.
이 환경엔 없으므로 **백엔드 로직은 결정적 pytest로 실제 검증**하고, **화면 정합은 HTML
스냅샷 parity**로, **배포는 로컬 스텁/미수행**으로 대체한다.
