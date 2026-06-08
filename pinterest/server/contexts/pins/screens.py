# -*- coding: utf-8 -*-
"""화면 렌더: 보드 masonry 페이지. UI parity(스냅샷 일치)의 대상.

실 강의 데모는 Playwright exactness gate로 픽셀을 비교하지만, 이 환경
(브라우저·compose 비가용)에서는 결정적 HTML 스냅샷 parity로 대체한다.
캐노니컬 데모 보드를 masonry.layout으로 배치해 결정적 HTML을 만든다.
"""
from server.contexts.pins import masonry
from server.contexts.pins.pin import Pin

BOARD_NAME = "인테리어 영감"
COLUMNS = 3

# 캐노니컬 데모 핀(width=236 → 표시 높이=height). 열 균형을 보이도록 높이를 다양화.
DEMO_PINS = [
    Pin("pin1", "노을 해변", 236, 354),
    Pin("pin2", "미니멀 책상", 236, 236),
    Pin("pin3", "라떼 아트", 236, 314),
    Pin("pin4", "북유럽 거실", 236, 420),
    Pin("pin5", "산악 트레일", 236, 266),
    Pin("pin6", "감성 타이포", 236, 180),
]


def _render_board():
    cols = masonry.layout(DEMO_PINS, COLUMNS)
    col_html = ""
    for col in cols:
        items = "".join(
            f'<article class="pin" style="height:{p.display_height}px">{p.title}</article>'
            for p in col.pins
        )
        col_html += f'<div class="col">{items}</div>'
    return (
        '<main class="board">'
        f'<h1>{BOARD_NAME}</h1>'
        f'<div class="masonry" data-cols="{COLUMNS}">{col_html}</div>'
        '</main>'
    )


SCREENS = {"board": _render_board()}


def render(screen):
    return SCREENS[screen]
