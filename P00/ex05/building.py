from sys import argv, stdin


def display_text_statistics(text: str) -> None:
    """Count and display character statistics for a given text."""
    upper = 0
    lower = 0
    punctuation = 0
    space = 0
    digit = 0

    for char in text:
        if char.isupper():
            upper += 1
        elif char.islower():
            lower += 1
        elif char in "!\"#$%&'()*+,-./:;<=>?@[\\]^_`{|}~":
            punctuation += 1
        elif char.isspace():
            space += 1
        elif char.isdigit():
            digit += 1

    print(f"The text contains {len(text)} characters:")
    print(f"{upper} upper letters")
    print(f"{lower} lower letters")
    print(f"{punctuation} punctuation marks")
    print(f"{space} spaces")
    print(f"{digit} digits")


def main() -> None:
    """Retrieve user input and display its character statistics."""
    if len(argv) > 2:
        print("AssertionError: more than one argument is provided")
        return
    if len(argv) == 1 or not argv[1]:
        print("What is the text to count?")
        try:
            input_string = stdin.readline()
        except KeyboardInterrupt:
            return
    else:
        input_string = argv[1]

    display_text_statistics(input_string)


if __name__ == "__main__":
    main()
