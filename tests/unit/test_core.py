import pytest

from app.core import greet


def test_greet_returns_message():
    assert greet("Alice") == "Hello, Alice!"


def test_greet_strips_whitespace():
    assert greet("  Bob  ") == "Hello, Bob!"


@pytest.mark.parametrize("name", ["", "   "])
def test_greet_rejects_blank(name):
    with pytest.raises(ValueError):
        greet(name)
