import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    pattern = r'^<iframe.* src="((\w|:|/|\.|\d)+)".*></iframe>$'

    if result := re.search(pattern, s):
        embed_link = result.group(1)

        try:
            domain = re.search(
                r"^((\w|:|/|\.|\d)+)/embed/(\w|:|/|\.|\d)+$", embed_link
            ).group(1)

        except:
            return None
        
        match (domain):
            case "http://youtube.com":
                return embed_link.replace(
                    "http://youtube.com/embed/", "https://youtu.be/"
                )
            case "http://www.youtube.com":
                return embed_link.replace(
                    "http://www.youtube.com/embed/", "https://youtu.be/"
                )
            case "https://youtube.com":
                return embed_link.replace(
                    "https://youtube.com/embed/", "https://youtu.be/"
                )
            case "https://www.youtube.com":
                return embed_link.replace(
                    "https://www.youtube.com/embed/", "https://youtu.be/"
                )
            case _:
                return None
    else:
        return None


if __name__ == "__main__":
    main()