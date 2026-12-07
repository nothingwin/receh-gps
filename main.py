"""Entry for make.fun 'The GPS Has No Idea Where You Are'.

Writes one line to /output/entry.txt: a single line of dialogue in the
voice of a GPS unit speaking to a driver who is completely lost. The
comedy is the title premise itself — the calm, chirpy nav voice keeps
issuing directions while admitting it has no idea where they are either,
and the flat machine-deadpan tag lands on the one thing a GPS is
supposed to provide: certainty. The line is 114 characters, inside the
gate's 1-to-200-character cap.
"""

import os

LINE = (
    "In 200 metres, turn left. I have no idea where we are either, but "
    "one of us has to sound sure. It will not be you."
)
assert 1 <= len(LINE) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
