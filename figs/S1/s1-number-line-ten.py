"""Chapter 2: the number line from 0 to 10."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403



def tikz() -> str:
    return number_line(0, 0, 0, 10, 0.95, size="\\Large", tick=0.18)
