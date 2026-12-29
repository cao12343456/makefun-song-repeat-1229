import os

ENTRY = "'Mr. Brightside' has lived in my headphones since a 2 a.m. dorm hallway singalong, and I still restart it before the last chorus because ending it feels like leaving everyone there."


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
