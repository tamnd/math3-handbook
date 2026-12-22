"""A10, Chapter 2, fig:lexh-ladder. The long exact sequence as a spiral.

The curve is (R cos t, r sin t + h t / (2 pi)). In each turn the groups of A, B and C stand at t = 218, 270 and 322
degrees in front, and the connecting morphism goes behind to the next turn. The program checks that the front of a
turn stays above the back of the turn before.
"""

from math import cos, radians, sin

from mhb.figlib import FULL, figure

R, r, h = 1.9, 0.14, 1.0


def at(t):
    return (R * cos(radians(t)), r * sin(radians(t)) + h * t / 360)


for s in range(-90, 91, 5):               # the same x on the front of one turn and on the back of the one before
    front, back = at(270 + s), at(90 - s)
    assert abs(front[0] - back[0]) < 1e-9
    if abs(s) < 60:
        assert front[1] - back[1] > 0.04

ALT = ("A spiral with three turns, from the bottom to the top. On the front of each turn stand the cohomology groups "
       "of A, B and C in one degree: i minus 1, i and i plus 1. Black arrows go from A to B and from B to C. A "
       "colored arrow with the name delta goes from C behind the spiral to A of the next turn.")


def piece(c, t0, t1, **kw):
    n = 40
    c.path([at(t0 + (t1 - t0) * k / n) for k in range(n + 1)], arrow="->", **kw)


@figure("a10-lexh-ladder", size=(FULL, 3.3), alt=ALT)
def ladder(c):
    names = ("i-1", "i", "i+1")
    for k, d in enumerate(names):
        T = 360 * k
        piece(c, T + 232, T + 258, width=0.9)
        piece(c, T + 282, T + 308, width=0.9)
        for t, X in ((218, "A"), (270, "B"), (322, "C")):
            c.label(at(T + t), f"H^{{{d}}}({X})", pos="center")
        if k < 2:
            piece(c, T + 337, T + 563, color="accent", width=0.9)
            x, y = at(T + 450)
            c.label((x, y), r"\delta", pos="center", color="accent", halo=True)
    piece(c, 90, 203, color="muted", width=0.7, dash="dashed")
    piece(c, 1057, 1170, color="muted", width=0.7, dash="dashed")
