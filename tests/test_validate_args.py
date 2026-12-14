from chronicle.utility.validate_args import (
    add,
    describe,
    import_and_export,
    list_a,
    mark,
    pick,
    remove,
    validate_args,
)


def test_validate_args():
    """Test validate args func"""
    args = [
        ["add", "cars"],
        ["list"],
        ["pick", "movie", "horror", "104"],
        ["remove"],
        ["foo"],
    ]
    
    assert validate_args(args[0]) == add(args[0][1:])
    assert validate_args(args[1]) == list_a(args[1][1:])
    assert validate_args(args[3]) == remove(args[3][1:])
    assert validate_args(args[4]) == False


def test_validate_add():
    """Test add function"""
    args_add = [
        [],
        ["cars"],
        ["cars", "foo"],
    ]

    assert add(args_add[0]) == False
    assert add(args_add[1]) == True
    assert add(args_add[2]) == False


def test_remove():
    """Test remove function"""
    args = [
        [],
        ["cars"],
        ["remove", "cars", "foo"],
    ]
    
    assert remove(args[0]) == False
    assert remove(args[1]) == True
    assert remove(args[2]) == False


def test_list_a():
    """Test list function"""
    args = [
        [],
        ["movies"],
        ["shows"],
        ["all"],
        ["cars", "foo"],
        ["cars"],
        ["shows", "movies"]
    ]
    
    assert list_a(args[0]) == False
    assert list_a(args[1]) == True
    assert list_a(args[2]) == True
    assert list_a(args[3]) == True
    assert list_a(args[4]) == False
    assert list_a(args[5]) == False
    assert list_a(args[6]) == False


def test_pick():
    args = [
        ["movie", "horror", "104"],
        ["book", "horror", "200"],
        ["show"],
        ["movie", "show"],
        ["movie", "horror", "show"],
    ]

    assert pick(args[0]) == True
    assert pick(args[1]) == False
    assert pick(args[2]) == False
    assert pick(args[3]) == False
    assert pick(args[4]) == False

def test_mark():
    args = [
        ["cars", "9.5"],
        ["cars", "9.5", "terrific movie loved every second of it"],
        ["cars"],
        ["cars", "terrific movie"]
    ]

    assert mark(args[0]) == True
    assert mark(args[1]) == True
    assert mark(args[2]) == False
    assert mark(args[3]) == False

def test_describe():
    args = [
        ["independance day"],
        ["cars", "cars 2"],
        ["90"],
    ]

    assert describe(args[0]) == True
    assert describe(args[1]) == False
    assert describe(args[2]) == True

def test_import_and_export():
    args = [
        ["import", "chronicle.json"],
        ["export", "csv"],
        ["import"]
    ]

    assert import_and_export(args[0]) == True
    assert import_and_export(args[1]) == True
    assert import_and_export(args[2]) == False

