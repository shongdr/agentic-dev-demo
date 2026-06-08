# 회귀 검증 범위 (retained)

| 표면 | 분류 | 검증 |
| --- | --- | --- |
| 핀·masonry·repin | direct | `test_masonry.py`, `test_repin.py`, `test_board.py` |
| 홈 피드(기존) | shared | `test_regression.py` |
| 보드 화면 | direct | `test_screen_parity.py` + `run_ui_parity.py` |

선정 근거: 저장(repin)은 보드별 핀 저장소를 홈 피드와 공유하므로 회귀 범위를 홈 피드까지 넓힌다.
