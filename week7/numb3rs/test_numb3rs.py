import pytest
from numb3rs import validate

def test_wrong():
    assert validate('0')==False
    assert validate('12.0')==False
    assert validate('41.142.')==False
    assert validate('123.021.02.0')==False
    assert validate('256.255.254.124')==False
    assert validate('5.124.00.0')==False
    assert validate('5.04.20.0')==False

def test_correct():
    assert validate('255.254.200.100')==True
    assert validate('255.254.200.0')==True
    assert validate('0.0.0.0')==True
    assert validate('99.212.30.23')==True