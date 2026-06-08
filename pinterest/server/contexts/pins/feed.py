# -*- coding: utf-8 -*-
"""홈 피드: 팔로우한 보드의 핀을 모아 보여준다(기존 흐름 = 회귀 검증 surface).

repin 저장소(board_pins)를 공유하므로, 저장 기능 추가가 피드를 깨지 않는지 회귀로 본다.
"""


class FeedService:
    def __init__(self, repins):
        self.repins = repins

    def home(self, following):
        """팔로우한 보드들의 핀을 최신순으로 합치고 중복을 제거한다."""
        out, seen = [], set()
        for board_id in following:
            for pin_id in self.repins.board_pins(board_id):
                if pin_id not in seen:
                    seen.add(pin_id)
                    out.append(pin_id)
        return out
