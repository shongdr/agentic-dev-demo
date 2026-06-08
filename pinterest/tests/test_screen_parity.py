# -*- coding: utf-8 -*-
"""UI parity: board masonry 렌더가 스냅샷과 일치 (Playwright exactness 대용)."""
import pathlib

from server.contexts.pins import screens

SNAP = (pathlib.Path(__file__).resolve().parents[1]
        / "sdd/04_verify/10_test/ui_parity/board.html")


def test_board_screen_parity():
    want = SNAP.read_text(encoding="utf-8").strip()
    got = screens.render("board").strip()
    assert got == want


def test_board_screen_essentials():
    html = screens.render("board")
    assert 'class="masonry"' in html
    assert 'data-cols="3"' in html
    assert html.count('class="pin"') == 6  # 데모 핀 6개
