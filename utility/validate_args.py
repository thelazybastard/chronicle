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
    pass

def remove(arg):
    pass

def list(arg):
    pass

def pick(arg):
    pass