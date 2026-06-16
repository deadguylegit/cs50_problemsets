import random


def main():
    score = 0
    level = get_level()

    for _ in range(10):
        wrong = 0
        x = generate_integer(level)
        y = generate_integer(level)

        while True:

            correct = False
            try:
                ans = int(input(f"{x} + {y} = "))
                if ans == x + y:
                    correct = True

            except ValueError:
                pass

            if correct == True:
                score += 1
                break
            else:
                wrong += 1
                print("EEE")

            if wrong == 3:
                print(f"{x} + {y} = {x+y}")
                break

    print(f"Score: {score}")


def get_level():
    while True:
        try:
            n = int(input("Level: "))

            if not n in [1, 2, 3]:
                pass
            else:
                break

        except ValueError:
            pass

        except KeyboardInterrupt:
            break

    return n


def generate_integer(level):
    if level == 1:
        integer = random.randrange((10 ** (level - 1)) - 1, (10**level))
    else:
        integer = random.randrange((10 ** (level - 1)), (10**level))
    
    return integer

if __name__ == "__main__":
    main()
