# -*- coding: utf-8 -*-
"""핀 생성(종횡비 높이) + masonry 열 균형(결정적)."""
import pytest

from server.contexts.pins import masonry


def test_pin_display_height(pins):
    # width=236 → 표시 높이 = height
    p = pins.create("a", 236, 354)
    assert p.display_height == 354
    # width=472 → 절반 스케일
    q = pins.create("b", 472, 354)
    assert q.display_height == 177


def test_pin_rejects_nonpositive(pins):
    with pytest.raises(ValueError):
        pins.create("bad", 0, 100)


def test_masonry_balances_columns(pins):
    # 높이 [300,300,300,300] · 2열 → 각 열 600으로 균형
    items = [pins.create(f"p{i}", 236, 300) for i in range(4)]
    cols = masonry.layout(items, columns=2)
    assert [c.height for c in cols] == [600, 600]
    assert [len(c.pins) for c in cols] == [2, 2]


def test_masonry_picks_shortest_column(pins):
    # 큰 핀 하나가 한 열을 채우면 다음 핀은 다른(짧은) 열로 간다
    big = pins.create("big", 236, 500)
    a = pins.create("a", 236, 100)
    b = pins.create("b", 236, 100)
    cols = masonry.layout([big, a, b], columns=2)
    assert cols[0].pins == [big]          # 첫 핀 → 0열
    assert cols[1].pins == [a, b]         # 0열이 길어 나머지는 1열


def test_masonry_deterministic(pins):
    items = [pins.create(f"p{i}", 236, h) for i, h in enumerate([180, 260, 320, 200])]
    a = masonry.layout(items, columns=3)
    b = masonry.layout(items, columns=3)
    assert [(c.height, [p.id for p in c.pins]) for c in a] == \
           [(c.height, [p.id for p in c.pins]) for c in b]
