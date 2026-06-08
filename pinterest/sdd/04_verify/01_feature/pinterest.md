# 핀터레스트 보드 · 검증 (retained): 회귀 4분면

> proof: `python3 proof/run_proof.py` → 13/13 PASS (exit 0).

| 분면 | 검증 대상 | 수용기준 | 결과 |
| --- | --- | --- | --- |
| 기능 | 핀 생성→종횡비 높이 | AC-1 | PASS |
| 알고리즘 | masonry 열 균형(가장 짧은 열) | AC-2 | PASS · 결정적 |
| 멱등 | 같은 핀+보드 저장 중복 0 | AC-3 | PASS · replay |
| 집계 | 저장 수 = 담은 보드 수 | AC-4 | PASS |
| 정렬 | 보드 핀 최신순 | AC-5 | PASS |
| 화면 | board 스냅샷 일치 | AC-6 | PASS · ui_parity 1/1 |
| 회귀 | 홈 피드 무손상 | shared | PASS |

## Residual Risk
- 실 브라우저(Playwright) 픽셀 비교·compose 부팅은 데모 범위 밖: HTML parity로 대체.
- 실 이미지 업로드·CDN·검색/추천은 미구현(메타 width×height로 대체).
