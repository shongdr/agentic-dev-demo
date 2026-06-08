# 핀터레스트 보드 · current-state

> 03_build: Overwrite Rule(지금 상태 1벌).

## Absorbed Planning
- `01_planning/01_feature/pinterest_feature_spec.md` (AC-1~AC-6)
- `02_plan/01_feature/pinterest_todos.md` (T1~T5)

## Runtime Assembly
- `PinService.create(title, w, h)` → `Pin.display_height`(종횡비)
- `masonry.layout(pins, columns)` → 가장 짧은 열에 배치한 `Column[]`
- `RepinService.save(pin, board)` → 멱등 저장 / `board_pins`(최신순) / `repin_count`(보드 수)
- `FeedService.home(following)` → 팔로우 보드 핀 합산(회귀 surface)
- 화면: `screens.render("board")` → masonry HTML

## Modules
| 모듈 | 책임 | AC |
| --- | --- | --- |
| `contexts/pins/pin.py` | 핀 생성·종횡비 표시 높이 | 1 |
| `contexts/pins/masonry.py` | 열 균형 배치(결정적 핵심) | 2 |
| `contexts/pins/repin.py` | 저장 멱등·카운트·최신순 | 3·4·5 |
| `contexts/pins/board.py` | 보드 메타 | - |
| `contexts/pins/screens.py` | board masonry 화면 | 6 |
| `contexts/pins/feed.py` | 홈 피드(회귀) | - |
| `shared/idem.py` | idempotency_key | 3 |

## Current Behavior
핀 생성(종횡비 높이) → masonry 열 균형 배치 → 같은 핀+보드 저장은 멱등(중복 0) →
저장 수 = 담은 보드 수 → 보드 핀은 최신순. board 화면은 승인 스냅샷과 일치.
