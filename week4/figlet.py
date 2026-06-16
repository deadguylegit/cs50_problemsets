from pyfiglet import Figlet
from random import choice
import sys

if len(sys.argv) == 3 or len(sys.argv) == 1:
    f = Figlet()

    if not sys.argv[2] in f.getFonts():
        sys.exit("Invalid Usage.")

    if not (sys.argv[1] == "-f" or sys.argv[1] == "--font"):
        sys.exit("Invalid Usage.")

    text = input("Input: ")

    if len(sys.argv) == 3:
        f.setFont(font=sys.argv[2])
        print(f.renderText(text))

    else:
        f.setFont(font=choice(f.getFonts()))
        print(f.renderText(text))

else:
    sys.exit("Invalid Usage.")
