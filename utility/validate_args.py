def validate_args(args):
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
    return arg[0] in ["movies", "shows", "all"] if arg and len(arg) == 1 else False

def pick(arg):
    """Validate pick argument"""
    return len(arg) == 3