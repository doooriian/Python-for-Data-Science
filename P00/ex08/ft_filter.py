def ft_filter(function, iterable):
    (
        "filter(function or None, iterable) --> filter object\n\n"

        "Return an iterator yielding those items of iterable for which "
        "function(item)\nis true. If function is None, return the items that "
        "are true."
    )
    for element in iterable:
        if function is None:
            if element:
                yield element
        elif function(element):
            yield element
