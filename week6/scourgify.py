import sys
import csv


def main():
    inputf, outputf = get_file()
    names = get_name(inputf)
    with open(outputf, "w") as output:
        writer = csv.DictWriter(output, fieldnames=names[0].keys())

        writer.writeheader()
        for student in names:
            writer.writerow(student)


def get_file():
    try:
        if len(sys.argv) > 3:
            sys.exit("Too many command-line arguments")
        if len(sys.argv) < 3:
            sys.exit("Too few command-line arguments")

        input_filename = sys.argv[1]
        output_filename = sys.argv[2]
        input_extension = input_filename.rsplit(".", maxsplit=1)[1]
        output_extension = output_filename.rsplit(".", maxsplit=1)[1]

        if input_extension != "csv" or output_extension != "csv":
            sys.exit("Not CSV file")
    except FileNotFoundError:
        sys.exit(f"Could not read {input_filename}")

    return input_filename, output_filename


def get_name(filename):
    names = []
    with open(filename) as file:
        reader = csv.DictReader(file)
        for student in reader:
            last_name, first_name = student["name"].split(",")
            names.append(
                {"first": first_name.strip(), "last": last_name, "house": student["house"]}
            )

    return names


if __name__ == "__main__":
    main()