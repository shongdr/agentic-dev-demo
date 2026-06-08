# -*- coding: utf-8 -*-
"""저장(repin): 핀을 보드에 저장. 같은 핀+보드는 멱등(1회), 저장 수 집계, 최신순.

idempotency_key((pin, board)) 로 중복 저장을 차단한다(auth signup 멱등과 동형).
"""
from dataclasses import dataclass, replace

from server.shared.idem import IdempotencyStore, idempotency_key


@dataclass
class RepinResult:
    status: str  # saved
    pin_id: str = ""
    board_id: str = ""
    idempotency_key: str = ""
    replay: bool = False


class RepinService:
    def __init__(self, idem=None):
        self.idem = idem or IdempotencyStore()
        self._saves = []  # list[(seq, board_id, pin_id)]
        self._seq = 0

    def save(self, pin_id, board_id, *, idem_key=None):
        key = idem_key or idempotency_key({"pin": pin_id, "board": board_id})

        def _do():
            self._seq += 1
            self._saves.append((self._seq, board_id, pin_id))
            return RepinResult("saved", pin_id=pin_id, board_id=board_id,
                               idempotency_key=key)

        res, replay = self.idem.issue_once(key, _do)
        return replace(res, replay=replay)

    def board_pins(self, board_id):
        """보드의 핀 id 목록 — 최근 저장 순(desc)."""
        rows = [(seq, pid) for (seq, bid, pid) in self._saves if bid == board_id]
        return [pid for _, pid in sorted(rows, reverse=True)]

    def repin_count(self, pin_id):
        """핀을 담은 서로 다른 보드 수."""
        return len({bid for (_, bid, pid) in self._saves if pid == pin_id})
