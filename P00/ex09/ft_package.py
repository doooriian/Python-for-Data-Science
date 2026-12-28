def count_in_list(items, target) -> int:

    count = 0
    for item in items:
        if item == target:
            count += 1

    return count
