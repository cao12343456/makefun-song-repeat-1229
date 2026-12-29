"""Write my make.fun entry about the song stuck on repeat.

The entry text lives in ENTRY below. Running this script drops it into
entry.txt inside whichever output directory is available, so the bounty
runner can pick it up.
"""

import os

ENTRY = (
    "'Mr. Brightside' has lived in my headphones since a 2 a.m. dorm "
    "hallway singalong, and I still restart it before the last chorus "
    "because ending it feels like leaving everyone there."
)


def output_dir():
    # Prefer the runner's /output; fall back to a local folder for testing.
    if os.path.isdir("/output"):
        return "/output"
    fallback = os.path.join(os.getcwd(), "output")
    os.makedirs(fallback, exist_ok=True)
    return fallback


def main():
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {target}")


if __name__ == "__main__":
    main()
