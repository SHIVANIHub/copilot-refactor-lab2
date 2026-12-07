import pytest

from main import bubble_sort, sum_of_squares



@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([2, 2, 1, 1], [1, 1, 2, 2]),
        ([5], [5]),
        ([], []),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_sorts_in_place_and_returns_same_list():
    values = [4, 2, 3, 1]

    result = bubble_sort(values)

    assert result is values
    assert values == [1, 2, 3, 4]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([-2, 3], 13),
        ([0, 0, 0], 0),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_iterables():
    assert sum_of_squares(x for x in range(1, 4)) == 14
