# -*- coding: utf-8 -*-
"""pytest 픽스처 + 패키지 경로. 결정적: 인메모리 서비스, 실시간·난수 비의존."""
import os
import sys

import pytest

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from server.contexts.pins.board import BoardService  # noqa: E402
from server.contexts.pins.feed import FeedService  # noqa: E402
from server.contexts.pins.pin import PinService  # noqa: E402
from server.contexts.pins.repin import RepinService  # noqa: E402


@pytest.fixture
def pins():
    return PinService()


@pytest.fixture
def boards():
    return BoardService()


@pytest.fixture
def repins():
    return RepinService()


@pytest.fixture
def feed(repins):
    return FeedService(repins), repins
