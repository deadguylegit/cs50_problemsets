import pytest
from um import count

def test_multi_words():
    assert count('pneumoencephalography')==0
    assert count('maximum')==0
    assert count('presume')==0

def test_single_words():
    assert count('Hi,um, helo.')==1
    assert count('ummmm')==0
    assert count('Um, waasup.')==1
    assert count('Sorry, UM.')==1
