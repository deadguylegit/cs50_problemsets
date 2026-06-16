import pytest
import seasons
from datetime import date
from datetime import timedelta

def test_format():

    with pytest.raises((SystemExit)):
        seasons.get_date("16-12-2009")

    with pytest.raises((SystemExit)):
        seasons.get_date("12-2009-16")

    with pytest.raises((SystemExit)):
        seasons.get_date("2009-16-12")

    with pytest.raises((SystemExit)):
        seasons.get_date("2009-16-12")

    with pytest.raises((SystemExit)):
        seasons.get_date("two thousand nine")


def test_minute_conversion():
    yesterday=date.today()-timedelta(1)
    assert (seasons.age_in_minutes(yesterday)) == 1440

    yesteryear=date.today()-timedelta(365)
    assert (seasons.age_in_minutes(yesteryear)) == 1440*365


def test_words_conversion():
    assert (seasons.num_to_words(1440)) == "one thousand, four hundred and forty"

    assert (seasons.num_to_words(-1440)) == "minus one thousand, four hundred and forty"
