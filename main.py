"""Entry for make.fun bounty: One Image: A Friendly Robot Trying to Bake Bread.

Writes the 1024x1024 picture (robot.png, shipped in this repository)
to output.png in the current directory and prints its path.
"""

import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "robot.png"
    if not source.is_file():
        print("robot.png missing", file=sys.stderr)
        return 1
    dest = Path.cwd() / "output.png"
    if source != dest:
        shutil.copyfile(source, dest)
    print(dest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
