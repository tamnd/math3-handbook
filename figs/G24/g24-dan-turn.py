"""G24, Chapter 1, fig:dan-turn: the directed angle from l to m and from m to l.

Two lines l and m meet at P; the inclination of l is 20 degrees and that of m is 75 degrees. Panel (a) shows the
counterclockwise turn of 55 degrees that takes l to m, and panel (b) the turn of 125 degrees that takes m to l. The
program asserts that the two turns add up to 180 degrees.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from g24kit import dline, pt, same_mod180, turn_arrow  # noqa: E402

from mhb.figlib import figure  # noqa: E402

P = pt(0.0, 0.0)


def unit(deg):
    return pt(math.cos(math.radians(deg)), math.sin(math.radians(deg)))


L, M = unit(20.0), unit(75.0)
assert same_mod180(dline(P, P + L, P, P + M), 55.0)
assert same_mod180(dline(P, P + M, P, P + L), 125.0)


def lines(c):
    c.view(-1.3, 1.3, -1.1, 1.1)
    c.line(P - L, P + L, color="ink", width=0.8)
    c.line(P - M, P + M, color="ink", width=0.8)
    c.label(P + 1.25 * L, r"\ell", pos=-90)
    c.label(P + 1.1 * M, "m", pos=0)
    c.point(P, "P", pos=-60)


ALT = ("Two panels with the same two lines l and m through a point P; l rises gently to the right and m rises "
       "steeply. In (a) an arrow turns counterclockwise from l to m through the small angle between them, marked "
       "the directed angle from l to m. In (b) an arrow starts on m and turns counterclockwise through the larger "
       "angle until it lies along l, marked the directed angle from m to l.")


@figure("g24-dan-turn", size=(4.6, 2.0), panels=2, alt=ALT)
def turn(a, b):
    lines(a)
    turn_arrow(a, P, P + L, P + M, 0.55, label=r"\measuredangle(\ell, m)", pos=30)
    a.caption = r"from $\ell$ to $m$"
    lines(b)
    turn_arrow(b, P, P + M, P + L, 0.45, label=r"\measuredangle(m, \ell)", pos=150)
    b.caption = r"from $m$ to $\ell$"
