import pytest
from bank import value


def test_startswith_hello():
    assert value("hello wassup") == 0
    assert value("wassup hello") == 100
    assert value("Hello") == 0


def test_startswith_h():
    assert value("hiiii hello") == 20
    assert value("hhello hi HEllo") == 20


def test_int():
    assert value("4hello") == 100
    assert value("h3ll0") == 20
