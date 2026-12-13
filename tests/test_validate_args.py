from utility.validate_args import validate_args, add, remove, list

def test_validate_args():
    args = [
        ["add", "cars"],
        ["list"],
        ["pick", "movie", "horror", "104"],
        ["remove"],
        ["foo"],
    ]
    
    assert validate_args(args[0]) == add(args[0][1:])
    assert validate_args(args[1]) == list(args[0][1:])
    assert validate_args(args[3]) == remove(args[0][1:])
    assert validate_args(args[4]) == False

def test_validate_add():
    args_add = [
        ["add"],
        ["add", "cars"],
        ["add", "cars", "foo"],
        ["add", "cars"]
    ]

    assert add(args_add[0]) == False
    assert add(args_add[1]) == True
    assert add(args_add[2]) == False
    assert add(args_add[3]) == False

def test_remove():
    args = [
        ["remove"],
        ["remove", "cars"],
        ["remove", "cars", "foo"],
        ["remove", "cars"]
    ]
    
    assert remove(args[0]) == False
    assert remove(args[1]) == True
    assert remove(args[2]) == False
    assert remove(args[3]) == False

def test_list_list():
    args = [
        ["list"],
        ["list", "movies"],
        ["list", "shows"],
        ["list", "all"],
        ["list", "cars", "foo"],
        ["list", "cars"]
    ]
    
    assert list(args[0]) == False
    assert list(args[1]) == True
    assert list(args[2]) == False
    assert list(args[3]) == False
