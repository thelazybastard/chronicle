import sys

from chronicle.utility import validate_args


def main() -> None:
    args = sys.argv[1:]

    if not validate_args.validate_args(args):
        print("Incorrect usage! type 'chronicle help' or view online documentation.")
        sys.exit(1)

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


if __name__ == "__main__":
    main()
