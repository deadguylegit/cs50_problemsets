import pytest
from jar import Jar


def test_init_():

    with pytest.raises(ValueError):
        jar = Jar(-1)

    jar = Jar()
    assert (jar.capacity) == 12
    assert (jar.size) == 0

    jar = Jar(1315)
    assert (jar.capacity) == 1315
    assert (jar.size) == 0


def test_deposit():
    jar = Jar()
    jar.deposit(3)
    assert (jar.size) == 3

    jar.deposit(7)
    assert (jar.size) == 10

    with pytest.raises(ValueError):
        jar.deposit(3)


def test_str_():
    jar = Jar()
    assert str(jar) == ""
    jar.deposit(3)
    assert str(jar) == "🍪🍪🍪"
    jar.deposit(2)
    assert str(jar) == "🍪🍪🍪🍪🍪"


def test_withdraw():
    jar = Jar()
    jar.deposit(12)

    jar.withdraw(2)
    assert (jar.size) == 10

    jar.withdraw(10)
    assert (jar.size) == 0

    with pytest.raises(ValueError):
        jar.withdraw(2)
