def main():
    while True:
        try:
            fuel = input("Fraction: ")
            convert(fuel)
        except ValueError, ZeroDivisionError:
            pass
        else:
            break
    print(gauge(convert(fuel)))


def convert(fraction):
    x, y = fraction.split("/")
    try:
        x = int(x)
        y = int(y)
    except ValueError:
        raise ValueError
    if y==0:
        raise ZeroDivisionError
    if 0 > x or x> y or y < 0:
        raise ValueError
    else:
        percentage = int(round((x / y) * 100))
        return percentage


def gauge(percentage):
    if percentage <= 1:
        return("E")
    elif percentage >= 99:
        return("F")
    else:
        return(f"{percentage}%")


if __name__ == "__main__":
    main()
