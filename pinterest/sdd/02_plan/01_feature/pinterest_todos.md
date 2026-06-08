# 핀터레스트 보드 · todos + 실행 계획

> S08 02_plan 산출물. 상위 명세: `sdd/01_planning/01_feature/pinterest_feature_spec.md`.

## Scope
핀터레스트 보드 페이지 한 기능을 **핀 생성 → masonry 배치 → 저장(repin) 멱등 → 저장 수 집계
→ 최신순 정렬 + 보드 화면 parity**까지 백엔드만 로컬로 구현·검증. 홈 피드는 회귀로 보호.

- In: 핀 생성, masonry 열 균형, repin 멱등/카운트, 보드 정렬, board 화면.
- Out: 실 이미지 업로드/CDN, 검색·추천, 팔로우 그래프 확장, 배포(rollout 미요청).

## Assumptions
- 강의 데모용 가상 서비스 — 실 이미지·계정 없음. 이미지는 `width×height` 메타로만 표현.
- masonry는 순수 함수(핀 높이 + 열 수 → 배치)로 결정적 검증(실시간·난수 비의존).
- 영속은 인메모리 스텁 — DB 스키마 없음(스키마 패리티 대상 아님).
- 화면 정합은 환경 제약상 Playwright exactness 대신 HTML 스냅샷 parity로 대체.

## Acceptance Criteria
- AC-1~AC-6 (`pinterest_feature_spec.md`) 전부 테스트 통과.
- 회귀(홈 피드) green. proof 게이트 exit 0 = 완료.

## Execution Checklist (비중첩 · 한 번에 하나만 in-progress)
- [x] T1 @backend-dev  핀 생성·종횡비 높이 — `server/contexts/pins/pin.py`  (AC-1)
- [x] T2 @backend-dev  masonry 열 균형 배치 — `server/contexts/pins/masonry.py`  (AC-2)
- [x] T3 @backend-dev  저장(repin) 멱등 + 카운트 + 최신순 — `server/contexts/pins/repin.py`, `board.py` (+ `shared/idem.py`)  (AC-3·4·5)
- [x] T4 @frontend-dev board masonry 화면 — `server/contexts/pins/screens.py`  (AC-6)
- [x] T5 @test-dev     proof 게이트 + UI parity — `tests/`, `run_ui_parity.py`

## Regression Scope
- direct: 핀·masonry·repin·보드 화면
- shared: 홈 피드(`server/contexts/pins/feed.py`) — repin 저장소를 공유
- 근거: `sdd/02_plan/10_test/regression_verification.md`

## Current Notes
- masonry 누적 높이는 표시 높이(display_height)만 합산(거터는 렌더 CSS에서만) → 산술 검증 단순화.
- rollout 미요청 — `05_operate`는 미수행 상태로만 기록.

## Validation
- `python3 -m compileall -q server` (build)
- `python3 proof/run_proof.py` → 13/13 PASS
- `python3 sdd/99_toolchain/01_automation/run_ui_parity.py` → ui_parity 1/1
