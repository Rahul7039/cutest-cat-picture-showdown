"""Write the entry image to /output/entry.png.

Deterministic, standard library only: copies the shipped cat.png
bytes unchanged to /output/entry.png.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "cat.png"), "/output/entry.png")


if __name__ == "__main__":
    main()
