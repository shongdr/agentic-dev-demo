# -*- coding: utf-8 -*-
"""masonry 레이아웃: 핀을 N개 열에 균형 배치(현재 가장 짧은 열 선택).

순수 함수 — 입력(핀 목록 + 열 수)에만 의존하므로 결정적으로 검증된다.
이 데모의 백엔드 핵심(= auth의 OTP 엔진에 대응하는 결정적 알고리즘).
"""
from dataclasses import dataclass, field


@dataclass
class Column:
    pins: list = field(default_factory=list)
    height: int = 0  # 누적 표시 높이(거터는 렌더 CSS에서만 적용)


def layout(pins, columns=3):
    """각 핀을 현재 누적 높이가 가장 작은 열에 넣는다(동률이면 가장 왼쪽).

    Returns: list[Column] (길이 == columns)
    """
    if columns <= 0:
        raise ValueError("열 수는 1 이상이어야 한다")
    cols = [Column() for _ in range(columns)]
    for pin in pins:
        i = min(range(columns), key=lambda c: (cols[c].height, c))
        cols[i].pins.append(pin)
        cols[i].height += pin.display_height
    return cols
