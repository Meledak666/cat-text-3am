import os

# Dry, specific, texting voice: a cat reporting an identity problem at 3 A.M.
TEXT = "someone is in the kitchen. it's me. but i also heard me in the bedroom, so wake up and tell us which one is real."


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("out", exist_ok=True)
        path = "out/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
