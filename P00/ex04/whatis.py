from sys import argv

if len(argv) > 2:
    print("AssertionError: more than one argument is provided")

elif len(argv) == 2:
    try:
        number = int(argv[1])
    except ValueError:
        print("AssertionError: argument is not an integer")
    else:
        if number % 2 == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")
