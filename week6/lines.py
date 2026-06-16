import sys


def main():
    file_name = get_file_name()

    with open(file_name) as file:
        reader = file.readlines()
        count = 0
        for line in reader:
            if line.lstrip().startswith("#") or line.strip(" ").startswith("\n"):
                pass
            else:
                count += 1

        print(count)


def get_file_name():
    try:
        file_name = sys.argv[1]
        extension = file_name.rsplit(".", maxsplit=1)[1]
        if extension != "py":
            sys.exit("Not a Python file")

        if len(sys.argv) > 2:
            sys.exit("Too many command-line arguments")

        if len(sys.argv) < 2:
            sys.exit("Too few command-line arguments")
    except FileNotFoundError:
        sys.exit("File does not exist")

    return file_name


if __name__ == "__main__":
    main()
