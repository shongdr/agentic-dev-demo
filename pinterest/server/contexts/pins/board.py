# -*- coding: utf-8 -*-
"""보드: 이름을 가진 핀 모음. 핀 목록 순서는 RepinService가 소유(최신순)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Board:
    id: str
    name: str


class BoardService:
    def __init__(self):
        self._boards = {}
        self._seq = 0

    def create(self, name):
        self._seq += 1
        bid = f"board{self._seq}"
        board = Board(bid, name)
        self._boards[bid] = board
        return board

    def get(self, board_id) -> Board:
        return self._boards[board_id]
