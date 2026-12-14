# Refactored bubble_sort function for improved efficiency
def bubble_sort(arr):
    """
    Sort a list of numbers in ascending order using bubble sort.

    Args:
        arr (list): List of numbers to sort.

    Returns:
        list: Sorted list in ascending order.

    The algorithm stops early if no swaps occur.
    """
    n = len(arr)

    for i in range(n):
        swapped = False

        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        if not swapped:
            break

    return arr


# Simplified sum_of_squares function
def sum_of_squares(numbers):
    """
    Calculate the sum of squares of numbers.

    Args:
        numbers (list): List of numbers.

    Returns:
        int or float: Sum of squares of all numbers.
    """
    return sum(x * x for x in numbers)