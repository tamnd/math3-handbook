"""S9, Chapter 11, fig:ivp-opening. The fence of the chapter as rectangles of painter-hours: (a) 4 painters for 6
hours, (b) 3 painters for 8 hours, (c) 8 painters for 3 hours. Each rectangle has 24 squares, one square for one
painter working one hour, so the three teams do the same work."""

from mhb.figlib import FULL, figure
from s9kit_ivp import area_rect

WORK = 24
TEAMS = [(4, 6), (3, 8), (8, 3)]
U = 0.3


@figure("s9-ivp-opening", size=(FULL, 1.9), panels=3, ratios=(1, 1, 1.3), share=True, alt="Three rectangles of 24 squares: 4 painters by 6 hours, 3 painters by 8 hours, and 8 painters by 3 hours.")
def opening(a, b, c):
    for cv, (p, h) in zip((a, b, c), TEAMS):
        assert p * h == WORK
        area_rect(cv, p, h, unit=U, wname=f"{p} painters", hname=f"{h} h")
        cv.caption = f"${p} \\times {h} = {WORK}$"
