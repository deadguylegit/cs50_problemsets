import pytest
from twttr import shorten


def test_upper():
    assert shorten("ANAEMIA") == "NM"
    assert shorten("QIDVNIQ PERBV") == "QDVNQ PRBV"


def test_lower():
    assert shorten("Me gustas ma amigos") == "M gsts m mgs"


def test_numeric():
    assert shorten("12345 67890") == "12345 67890"
    with pytest.raises(TypeError):
        shorten(123)


def test_alphanumeric():
    assert shorten("H3ll0 how are you?") == "H3ll0 hw r y?"
