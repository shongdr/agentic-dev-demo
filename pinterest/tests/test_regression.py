# -*- coding: utf-8 -*-
"""회귀: 기존 홈 피드(shared surface)가 저장(repin) 추가로 깨지지 않는다."""


def test_regression_home_feed(feed):
    fd, repins = feed
    repins.save("pin1", "b1")
    repins.save("pin2", "b1")
    repins.save("pin3", "b2")  # 팔로우하지 않는 보드
    # b1만 팔로우 → b1 핀만 최신순으로, b2(pin3) 제외
    assert fd.home(["b1"]) == ["pin2", "pin1"]
