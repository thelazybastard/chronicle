def validate_args(args):
    """picks function and returns values"""
    additional_args = args[1:]

    accepted_args = {
        "add": add(additional_args),
        "remove": remove(additional_args),
        "list": list(additional_args),
        "pick": pick(additional_args),
    }

    try:
        return accepted_args[args[0]]
    except KeyError:
        return False
    

def add(arg):
    """Validates add argument"""
    return len(arg) == 1

def remove(arg):
    """Validates remove argument"""
    return len(arg) == 1

def list(arg):
    """Validate list argument"""
    return len(arg) == 1 and arg[0] in ["movies", "shows", "all"]

def pick(arg):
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