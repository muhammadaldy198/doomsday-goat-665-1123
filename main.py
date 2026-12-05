"""Write the doomsday entry text."""

import os

TEXT = (
    "On 6 June 2027 at 06:06, one typo calls 665, the goat below "
    "the beast, and it calmly eats absolutely everything."
)


# The entry is a single line, well within the 200-character limit.
def main() -> None:
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            with open(os.path.join(directory, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(TEXT)
        except OSError:
            continue


if __name__ == "__main__":
    main()
