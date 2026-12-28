def count_in_list(items, target) -> int:
    """Return the number of items in the list that compare equal to target.

    Each item is compared with target using ==.
    Return 0 if the list is empty or no item matches."""

    count = 0
    for item in items:
        if item == target:
            count += 1

    return count
