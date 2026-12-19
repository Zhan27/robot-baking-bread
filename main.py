"""Entry: One Image - A Friendly Robot Trying to Bake Bread.

Writes the shipped 1024x1024 picture to /output/entry.png.
"""
import shutil
from pathlib import Path

def main() -> int:
    source = Path(__file__).resolve().parent / "robot.jpg"
    dest_dir = Path("/output")
    try:
        dest_dir.mkdir(parents=True, exist_ok=True)
    except OSError:
        dest_dir = Path.cwd() / "output"
        dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    shutil.copyfile(source, dest)
    print(dest)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
