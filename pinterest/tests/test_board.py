# -*- coding: utf-8 -*-
"""보드: 생성 + 핀 목록 최신순 정렬."""


def test_board_create(boards):
    b = boards.create("인테리어")
    assert b.id == "board1" and b.name == "인테리어"
    assert boards.get("board1").name == "인테리어"


def test_board_pins_recency_desc(repins):
    repins.save("pin1", "b1")
    repins.save("pin2", "b1")
    repins.save("pin3", "b1")
    assert repins.board_pins("b1") == ["pin3", "pin2", "pin1"]  # 최근 저장 순
