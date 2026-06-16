import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))


def validate(ip):
    pattern = r"^(\d+)\.(\d+)\.(\d+)\.(\d+)$"

    if result := re.search(pattern, ip):

        for num in result.groups():
            if len(num)!=1 and num[0]=='0':
                return False

            num = int(num)
            if not (0 <= num <= 255):
                return False

        return True
    return False


if __name__ == "__main__":
    main()