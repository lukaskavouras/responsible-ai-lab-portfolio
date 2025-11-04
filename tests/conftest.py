# Ensures tests can import the 'src' package reliably on Windows/Anaconda
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]   # project root
SRC = ROOT / "src"

# Put both ROOT (so 'src' is discoverable) and SRC (so 'common' works) on sys.path
paths = [str(SRC), str(ROOT)]
for p in paths:
    if p not in sys.path:
        sys.path.insert(0, p)
