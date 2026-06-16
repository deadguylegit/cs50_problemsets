import sys
from PIL import Image, ImageOps


def main():
    input_image, output_image = name()
    image(input_image, output_image)


def name():

    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")

    ext = ["jpg", "jpeg", "png"]

    input_name = sys.argv[1]
    output_name = sys.argv[2]

    input_extension = input_name.rsplit(".", maxsplit=1)[1]
    output_extension = output_name.rsplit(".", maxsplit=1)[1]

    if input_extension in ext:
        if output_extension in ext:
            if input_extension == output_extension:
                pass
            else:
                sys.exit("Input and output have different extensions")
        else:
            sys.exit("Invalid Output")
    else:
        sys.exit("Invalid Input")

    return input_name, output_name


def image(input_image, output_image):
    try:
        muppet = Image.open(input_image)
    except FileNotFoundError:
        sys.exit("Input does not exist")
    shirt = Image.open("shirt.png")
    resized_muppet = ImageOps.fit(muppet, shirt.size)
    resized_muppet.paste(shirt, shirt)
    resized_muppet.save(output_image)


if __name__ == "__main__":
    main()
