import re
import sys


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"^((?P<initial_hour>(\d){1,2})(:(?P<initial_minutes>(\d){2}))? (?P<initial_period>AM|PM)) to ((?P<final_hour>(\d){1,2})(:(?P<final_minutes>(\d){2}))? (?P<final_period>AM|PM))$"

    am_hours = {
        "12": 0,
        "1": 1,
        "2": 2,
        "3": 3,
        "4": 4,
        "5": 5,
        "6": 6,
        "7": 7,
        "8": 8,
        "9": 9,
        "10": 10,
        "11": 11,
    }

    pm_hours = {
        "12": 12,
        "1": 13,
        "2": 14,
        "3": 15,
        "4": 16,
        "5": 17,
        "6": 18,
        "7": 19,
        "8": 20,
        "9": 21,
        "10": 22,
        "11": 23,
    }

    if result := re.search(pattern, s):
        groups = result.groupdict(default=00)

        for k, v in groups.items():
            if v in {"AM", "PM"}:
                groups[k] = v
                continue
            groups[k] = int(v)

        if (
            (1 > groups["initial_hour"] or groups["initial_hour"] > 12)
            or (1 > groups["final_hour"] or groups["final_hour"] > 12)
            or (0 > groups["initial_minutes"] or groups["initial_minutes"] > 59)
            or (0 > groups["final_minutes"] or groups["final_minutes"] > 59)
        ):
            raise ValueError

        match (groups["initial_period"]):
            case "AM":
                initial_time = f"{am_hours[str(groups['initial_hour'])]:02d}:{groups['initial_minutes']:02d}"
            case "PM":
                initial_time = f"{(pm_hours[str(int(groups['initial_hour']))]):02d}:{groups['initial_minutes']:02d}"

        match (groups["final_period"]):
            case "AM":
                final_time = f"{am_hours[str(groups['final_hour'])]:02d}:{groups['final_minutes']:02d}"
            case "PM":
                final_time = f"{(pm_hours[str(int(groups['final_hour']))]):02d}:{groups['final_minutes']:02d}"

    else:
        raise ValueError

    return f"{initial_time} to {final_time}"


if __name__ == "__main__":
    main()
