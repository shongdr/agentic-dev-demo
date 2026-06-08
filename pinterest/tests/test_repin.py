# -*- coding: utf-8 -*-
"""저장(repin): 멱등 + 저장 수 집계."""


def test_repin_saves_to_board(repins):
    r = repins.save("pin1", "board1")
    assert r.status == "saved" and r.replay is False
    assert repins.board_pins("board1") == ["pin1"]


def test_repin_idempotent(repins):
    r1 = repins.save("pin1", "board1")
    r2 = repins.save("pin1", "board1")  # 같은 핀+보드 재저장
    assert r1.idempotency_key == r2.idempotency_key
    assert r2.replay is True
    assert repins.board_pins("board1") == ["pin1"]  # 중복 저장 없음


def test_repin_count_equals_distinct_boards(repins):
    repins.save("pin1", "board1")
    repins.save("pin1", "board2")
    repins.save("pin1", "board2")  # 멱등 → 카운트 영향 없음
    repins.save("pin1", "board3")
    assert repins.repin_count("pin1") == 3  # 서로 다른 보드 수
