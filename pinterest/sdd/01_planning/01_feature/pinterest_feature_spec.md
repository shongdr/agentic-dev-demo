# 핀터레스트 보드 · Acceptance Criteria (EARS)

> 01_planning: 요구사항을 검증 가능한 EARS로 정제. 이 명세가 가드레일.

**AC-1** When 사용자가 핀을 생성하면, the system shall 제목·이미지 크기(`width×height`)·
링크로 핀을 저장하고, 고정 열 폭(236px) 기준 종횡비 표시 높이를 결정한다.

**AC-2** When 보드 페이지를 N개 열로 렌더하면, the system shall 각 핀을 현재 누적 높이가
가장 작은 열에 배치한다(동률이면 가장 왼쪽 열). = masonry 열 균형.

**AC-3** When 같은 핀을 같은 보드에 다시 저장하면, the system shall 멱등성을 보장해
중복 저장하지 않는다(재요청은 replay).

**AC-4** The 핀의 저장 수(repin count)는 shall 그 핀을 담은 서로 다른 보드 수와 같다.

**AC-5** The 보드의 핀 목록은 shall 최근 저장 순(desc)으로 정렬된다.

**AC-6(화면)** The board 화면은 shall 승인된 디자인 스냅샷과 일치한다(UI parity).

## 검증 매핑

| AC | 테스트 |
| --- | --- |
| AC-1 | `tests/test_masonry.py::test_pin_display_height` |
| AC-2 | `tests/test_masonry.py::test_masonry_balances_columns`, `::test_masonry_deterministic` |
| AC-3 | `tests/test_repin.py::test_repin_idempotent` |
| AC-4 | `tests/test_repin.py::test_repin_count_equals_distinct_boards` |
| AC-5 | `tests/test_board.py::test_board_pins_recency_desc` |
| AC-6 | `tests/test_screen_parity.py` + `99_toolchain/01_automation/run_ui_parity.py` |
| 회귀 | `tests/test_regression.py` (홈 피드) |
