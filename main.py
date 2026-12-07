"""Entry for make.fun 'The GPS Has No Idea Where You Are'.

Writes one line to /output/entry.txt: a single line of dialogue in the
voice of a GPS unit speaking to a driver who is completely lost. The
line opens with a real navigation word, "Rerouting.", then reroutes the
driver to their childhood home — and closes with the machine admitting
it was happier there too, each clause raising the emotional stakes on
the first read. The line is 102 characters, inside the gate's
1-to-200-character cap.
"""

import os

LINE = (
    "Rerouting. Your new destination is your childhood home. You were "
    "happier there, and frankly, so was I."
)
assert 1 <= len(LINE) <= 200


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
