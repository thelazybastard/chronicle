import sys

from chronicle.utility import validate_args


def main() -> None:
    if not validate_args.validate_args(sys.argv[1:]):
        print("Incorrect usage! type 'chronicle help' or view online documentation.")
        sys.exit(1)


if __name__ == "__main__":
    main()
