"""Entry for make.fun 'The GPS Has No Idea Where You Are'.

Writes one line to /output/entry.txt: a single line of dialogue in the
voice of a GPS unit speaking to a driver who is completely lost. The
line opens as an ordinary navigation instruction — turn left onto your
own street — then lands the situation: the driver has lived there six
years and still needed directions, and the machine, in its calm helpful
register, promises to keep their secret. The line is 98 characters,
inside the gate's 1-to-200-character cap.
"""

import os

LINE = (
    "Turn left onto your street. You have lived here six years. I will "
    "not mention this part to anyone."
)
assert 1 <= len(LINE) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
