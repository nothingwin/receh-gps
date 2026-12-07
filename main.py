"""Entry for make.fun 'The GPS Has No Idea Where You Are'.

Writes one line to /output/entry.txt: a single line of dialogue in the
voice of a GPS unit speaking to a driver who is completely lost. The
line opens exactly like a real navigation instruction, then escalates
inside the situation — turn right, start a new life — and closes with
the chirpy machine helpfully offering to update the driver's home
address, each clause raising the stakes on the first read. The line is
104 characters, inside the gate's 1-to-200-character cap.
"""

import os

LINE = (
    "In three hundred metres, turn right, then immediately start a new "
    "life. I will update your home address."
)
assert 1 <= len(LINE) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
