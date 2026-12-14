"""Chapter 2: plates with 3 cookies, 1 cookie and 0 cookies."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from _s1 import *  # noqa: E402,F403


PLATES = [3, 1, 0]


def tikz() -> str:
    o = ""
    for k, n in enumerate(PLATES):
        x = k * 3.2
        o += dish(x, 0, 1.3, 0.75)
        places = [(-0.45, 0.12), (0.45, 0.12), (0.0, -0.25)][:n] if n != 1 else [(0, 0)]
        check_count("cookies", len(places), n)
        for dx, dy in places:
            o += cookie(x + dx, dy, 1.0)
        o += text(x, -1.25, str(n), "\\Huge")
    return o
