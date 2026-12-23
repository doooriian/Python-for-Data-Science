from typing import Any


def all_thing_is_obj(object: Any) -> int:
    input_type = type(object)
    allowed_types = (list, tuple, set, dict, str)

    if input_type not in allowed_types:
        print("Type not found")
    elif input_type is str:
        print(f"{object} is in the kitchen : {input_type}")
    else:
        print(f"{input_type.__name__.capitalize()} : {input_type}")
    return 42
