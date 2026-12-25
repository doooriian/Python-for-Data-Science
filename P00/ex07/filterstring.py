from sys import argv


def main() -> None:
    """Display words longer than the specified length."""
    if len(argv) != 3:
        print("AssertionError: the arguments are bad")
        return
    try:
        number = int(argv[2])
    except ValueError:
        print("AssertionError: the arguments are bad")
        return
    filtered = filter(lambda word: len(word) > number, argv[1].split())
    result = [word for word in filtered]
    print(result)


if __name__ == "__main__":
    main()
