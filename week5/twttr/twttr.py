def main():
    a = input("Whats the word? ")
    print(shorten(a))


def shorten(word):
    vowels = ["a", "e", "i", "o", "u"]
    for char in word:
        if char.lower() in vowels:
            word = word.replace(char, "")
    return word


if __name__ == "__main__":
    main()
