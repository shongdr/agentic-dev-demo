# -*- coding: utf-8 -*-
"""핀: 제목 + 이미지 크기(width×height) + 링크. 표시 높이는 종횡비로 결정.

실 이미지는 없고 메타(width×height)만 다룬다 → masonry가 결정적으로 검증된다.
"""
from dataclasses import dataclass

COL_W = 236  # 핀 열 폭(px) — 핀터레스트 기준값. 표시 높이 스케일 기준.


@dataclass(frozen=True)
class Pin:
    id: str
    title: str
    width: int
    height: int
    link: str = ""

    @property
    def display_height(self) -> int:
        """고정 열 폭(COL_W)에 맞춘 종횡비 스케일 높이."""
        return round(COL_W * self.height / self.width)


class PinService:
    def __init__(self):
        self._pins = {}
        self._seq = 0

    def create(self, title, width, height, link=""):
        if width <= 0 or height <= 0:
            raise ValueError("이미지 크기는 양수여야 한다")
        self._seq += 1
        pid = f"pin{self._seq}"
        pin = Pin(pid, title, width, height, link)
        self._pins[pid] = pin
        return pin

    def get(self, pin_id) -> Pin:
        return self._pins[pin_id]
