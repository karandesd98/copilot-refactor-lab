import pytest
from main import bubble_sort, sum_of_squares


def test_bubble_sort():
    assert bubble_sort([5, 3, 8, 1, 2]) == [1, 2, 3, 5, 8]


def test_bubble_sort_empty():
    assert bubble_sort([]) == []


def test_bubble_sort_sorted():
    assert bubble_sort([1, 2, 3]) == [1, 2, 3]


def test_bubble_sort_duplicates():
    assert bubble_sort([4, 2, 4, 1]) == [1, 2, 4, 4]


def test_sum_of_squares():
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_empty():
    assert sum_of_squares([]) == 0


def test_sum_of_squares_negative():
    assert sum_of_squares([-1, -2, -3]) == 14