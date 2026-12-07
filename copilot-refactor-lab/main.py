"""Small examples of sorting and numeric operations."""


def bubble_sort(arr):
    """Refactored: Sort a list of comparable elements in ascending order in place.
    Args:
        arr: The list to sort.

    Returns:
        The sorted list.
    """
    n = len(arr)

    for end in range(n - 1, 0, -1):
        swapped = False

        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True

        if not swapped:
            break

    return arr


def sum_of_squares(numbers):
    """Calculate the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers to square and sum.

    Returns:
        The sum of the squared values.
    """
    return sum(x**2 for x in numbers)