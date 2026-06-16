import random
import sys

def main():
    while True:
        try:
            n=int(input('Level: '))

            if n<=0:
                pass
            else:
                break
        except:
            pass

    number=random.randint(1,n)

    guess_number(number)

def guess_number(i):
    while True:
        try:
            guess=int(input('Guess: '))

            if guess<=0:
                pass

            elif guess==i:
                sys.exit('Just right!')

            elif guess<i:
                print('Too small!')

            else:
                print('Too large!')

        except ValueError:
            pass

        except KeyboardInterrupt:
            break

main()