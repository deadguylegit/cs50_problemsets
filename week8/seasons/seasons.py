from datetime import date
import sys
import re
import inflect


def main():
    input_date = str(input("Enter DOB [YYYY-MM-DD]: "))
    print(f"{num_to_words(age_in_minutes(get_date(input_date)))} minutes".capitalize())


def get_date(input_date):
    try:
        date_pattern = r"(?P<year>(\d){4})-(?P<month>(\d){2})-(?P<day>(\d){2})"
        if raw_date := re.fullmatch(date_pattern, input_date):
            date_of_birth = date(
                int(raw_date.group("year")),
                int(raw_date.group("month")),
                int(raw_date.group("day")),
            )
            return date_of_birth
        else:
            raise ValueError

    except (ValueError, TypeError):
        sys.exit('Invalid date')


def age_in_minutes(date_of_birth):
    today = date.today()
    return (today - date_of_birth).days * 24 * 60


def num_to_words(num):
    p = inflect.engine()
    return p.number_to_words(num, andword='')


if __name__ == "__main__":
    main()
