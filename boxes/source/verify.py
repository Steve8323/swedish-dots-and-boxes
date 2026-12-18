"""Run the finite certificates and separate physical checks serially."""
from pathlib import Path
import subprocess
import sys


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable Python assertions")
    for file in ("swedish.py", "universal.py", "path.py", "edges.py"):
        subprocess.run((sys.executable, "-BS", file), check=True,
                       cwd=Path(__file__).resolve().parent)
