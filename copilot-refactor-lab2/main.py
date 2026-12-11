def bubble_sort(values):
    """Sort a list of comparable values in ascending order.

    Args:
        values: The list of comparable values to sort.

    Returns:
        The sorted list.
    """
    for end in range(len(values) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the values in an iterable.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of the squares of the numbers.
    """
    return sum(number * number for number in numbers)
