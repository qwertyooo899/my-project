import pytest
from bank import average, find_user, slugify

def test_average(): assert average([2, 4, 6]) == 4
def test_average_single(): assert average([1]) == 1
def test_average_fraction(): assert average([1, 2]) == 1.5
def test_average_negative(): assert average([-1, 1]) == 0
def test_average_empty():
    with pytest.raises(ValueError): average([])
def test_find_user_found(): assert find_user({1: "Иван"}, 1) == "Иван"
def test_find_user_missing(): assert find_user({1: "Иван"}, 2) is None
def test_slugify_russian(): assert slugify("Привет, Мир!") == "privet-mir"
def test_slugify_spaces(): assert slugify("Hello   World") == "hello-world"
def test_slugify_punctuation(): assert slugify("Python!!! 3.12") == "python-3-12"
