from sys import argv


def get_morse_dictionary() -> dict[str, str]:
    """Return the Morse code dictionary."""
    nested_morse = {" ": "/",
                    "A": ".-",
                    "B": "-...",
                    "C": "-.-.",
                    "D": "-..",
                    "E": ".",
                    "F": "..-.",
                    "G": "--.",
                    "H": "....",
                    "I": "..",
                    "J": ".---",
                    "K": "-.-",
                    "L": ".-..",
                    "M": "--",
                    "N": "-.",
                    "O": "---",
                    "P": ".--.",
                    "Q": "--.-",
                    "R": ".-.",
                    "S": "...",
                    "T": "-",
                    "U": "..-",
                    "V": "...-",
                    "W": ".--",
                    "X": "-..-",
                    "Y": "-.--",
                    "Z": "--..",
                    "1": ".----",
                    "2": "..---",
                    "3": "...--",
                    "4": "....-",
                    "5": ".....",
                    "6": "-....",
                    "7": "--...",
                    "8": "---..",
                    "9": "----.",
                    "0": "-----"}

    return nested_morse


def main() -> None:
    """Retrieve user input and display its morse translation."""
    if len(argv) != 2:
        print("AssertionError: wrong number of arguments")
        return
    if not argv[1]:
        print("AssertionError: an empty argument is provided")
        return
    if not argv[1].isascii():
        print("AssertionError: the arguments are bad")
        return

    morse_translation = []
    morse_dictionary = get_morse_dictionary()
    for char in argv[1].upper():
        try:
            morse_translation.append(morse_dictionary[char])
        except KeyError:
            print("AssertionError: the arguments are bad")
            return
    print(" ".join(morse_translation))


if __name__ == "__main__":
    main()
