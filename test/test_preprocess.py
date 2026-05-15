import pytest 
from src.preprocess import clean_duration

def test_clean_duration_movie():
    assert clean_duration("90 min") == 90
    assert clean_duration("120 min") == 120

def test_clean_duration_seasons():
    assert clean_duration("1 Season") is None
    assert clean_duration("3 Seasons") is None

def test_clean_duration_invalid():
    assert clean_duration(None) is None
    assert clean_duration("invalid string") is None