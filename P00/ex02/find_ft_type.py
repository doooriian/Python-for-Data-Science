from typing import Any


def all_thing_is_obj(object: Any) -> int:
    object_type = type(object)
    allowed_types = (list, tuple, set, dict, str)

    if object_type not in allowed_types:
        print("Type not found")
    elif object_type is str:
        print(f"{object} is in the kitchen : {object_type}")
    else:
        print(f"{object_type.__name__.capitalize()} : {object_type}")
    return 42
