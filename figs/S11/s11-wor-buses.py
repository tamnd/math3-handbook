"""S11, Chapter 9, fig:wor-buses. 230 people go on a trip in buses with 50 seats. The program fills the buses one by one and
asserts that 5 buses are needed and that 230 / 50 = 4.6. Each bus is a bar of 50 seats with the used seats in grey."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _s11 import *
from _s11_wor import *

from mhb.figlib import figure  # noqa: E402

PEOPLE, SEATS = 230, 50
S = 0.1


ALT = ("Five bars of the same length for bus 1 to bus 5. The first four are full and marked 50. The bar of bus 5 "
       "is filled only up to 30, and its dashed rest is marked empty seats.")


@figure("s11-wor-buses", alt=ALT)
def tikz(_canvas) -> str:
    out, left, k, y = "", PEOPLE, 0, 0.0
    while left > 0:
        k += 1
        used = min(SEATS, left)
        segs = [(used, f"{used}", "n")] + ([(SEATS - used, "", "e")] if used < SEATS else [])
        c, _ = bar(0, y, segs, h=0.45, scale=S)
        out += c + rowlabel(0, y, f"bus {k}", h=0.45)
        left -= used
        y -= 0.65
    assert k == 5 and PEOPLE / SEATS == 4.6
    out += text(SEATS * S + 0.3, y + 0.65 + 0.22, "empty seats", anchor="west", color="muted", size="\\small")
    return out
