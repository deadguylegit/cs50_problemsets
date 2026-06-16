import pytest
from fuel import convert
from fuel import gauge


# convert
def test_negatives():
    with pytest.raises(ValueError):
        convert("-1/5")
    with pytest.raises(ValueError):
        convert("-2/-9")
    with pytest.raises(ValueError):
        convert("3/-6")


def test_str():
    with pytest.raises(ValueError):
        convert("c/d")
    with pytest.raises(ValueError):
        convert("awfc")
    with pytest.raises(ValueError):
        convert("1u/22e32")


def test_format():
    with pytest.raises(ValueError):
        convert("sadf")

    with pytest.raises(ValueError):
        convert("123\4")


def test_zero():
    with pytest.raises(ZeroDivisionError):
        convert("0/0")
    assert convert("0/13") == 0
    with pytest.raises(ZeroDivisionError):
        convert("1/0")


# gauge
def test_F():
    assert gauge(99) == "F"
    assert gauge(98) == "98%"
    assert gauge(100) == "F"


def test_E():
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(2) == "2%"


def test_other():
    assert gauge(45) == "45%"
