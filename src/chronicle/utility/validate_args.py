def validate_args(args: list[str]) -> bool:
    """picks function and returns values"""
    additional_args = args[1:]

    accepted_args = {
        "add": add(additional_args),
        "remove": remove(additional_args),
        "list": list_a(additional_args),
        "pick": pick(additional_args),
        "mark": mark(additional_args),
        "describe": describe(additional_args),
        "export": import_and_export(additional_args),
        "import": import_and_export(additional_args),
    }

    try:
        return accepted_args[args[0]]
    except KeyError:
        return False
    

def add(arg: list[str]) -> bool:
    """Validates add argument"""
    return len(arg) == 1

def remove(arg: list[str]) -> bool:
    """Validates remove argument"""
    return len(arg) == 1

def list_a(arg: list[str]) -> bool:
    """Validate list argument"""
    return len(arg) == 1 and arg[0] in ["movies", "shows", "all"]

def pick(arg: list[str]) -> bool:
    """Validate pick argument"""
    if len(arg) != 3:
        return False

    type = ["movie", "show"]

    if arg[0] not in type:
        return False

    if arg[1] in type or arg[2] in type:
        return False

    try:
        int(arg[2])
    except ValueError:
        return False

    return True

def mark(arg: list[str]) -> bool:
    length = len(arg)

    if length < 2 or length > 3:
        return False

    try:
        float(arg[1])
    except ValueError:
        return False
    else:
        return True

def describe(arg: list[str]) -> bool:
    return len(arg) == 1

def import_and_export(arg: list[str]) -> bool:
    return len(arg) == 2