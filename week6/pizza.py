import sys
import csv
from tabulate import tabulate


def main():

    print(tabulate(reader(get_name()), headers="firstrow", tablefmt="grid"))


def get_name():
    try:
        filename = sys.argv[1]
        extension = filename.rsplit(".", maxsplit=1)[1]

        if extension != "csv":
            sys.exit("Not a Python file")

        if len(sys.argv) > 2:
            sys.exit("Too many command-line arguments")

        if len(sys.argv) < 2:
            sys.exit("Too few command-line arguments")
    except FileNotFoundError:
        sys.exit("File does not exist")
    return filename


def reader(name):
    list = []
    with open(name) as file:
        reader = csv.reader(file)
        for row in reader:
            list.append(row)
    return list


if __name__ == "__main__":
    main()
