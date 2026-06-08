# board 화면 · 검증 (retained)

> 화면 캡쳐(핀터레스트 보드)에서 출발한 masonry 그리드.

- 캐노니컬 스냅샷: `sdd/04_verify/10_test/ui_parity/board.html`
- 게이트: `python3 sdd/99_toolchain/01_automation/run_ui_parity.py` → ui_parity 1/1 PASS
- 렌더 소스: `server/contexts/pins/screens.py` (DEMO_PINS 6개 · 3열)
- 핵심 요소: `.masonry[data-cols=3]` · 3개 `.col` · 핀 6개(`article.pin`, 종횡비 height)

## Residual Risk
- 픽셀 단위 exactness는 브라우저 비가용으로 미검증 → HTML 구조 parity로 대체.
