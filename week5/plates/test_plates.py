import pytest
from plates import is_valid

def test_len():
    assert is_valid('AdS03')==False
    assert is_valid(' Af')==False
    assert is_valid('12')==False
    assert is_valid('1234Abc')==False
    assert is_valid('ASDBiuhsd')==False
    assert is_valid('asd123481748')==False


def test_nums():
    assert is_valid('12AB')==False
    assert is_valid('Aj012k')==False
    assert is_valid('abW13')==True
    assert is_valid('ad12f')==False
def test_alphs():
    assert is_valid('asvbu')==True
    assert is_valid('abc1234')==False
    assert is_valid('xBwd')==True

def test_symbols():
    assert is_valid('Aa21.')==False
    assert is_valid('as21,:')==False