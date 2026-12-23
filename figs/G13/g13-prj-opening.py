"""G13, Chapter 7, fig:prj-opening. The 24 points of P^1(Q) with primitive integer vectors of height at most 4."""

from math import gcd

from mhb.figlib import FULL, figure

H, R = 4, 4.5
GRID = [(a, b) for a in range(-H, H + 1) for b in range(-H, H + 1)]
MARKED = [(a, b) for a, b in GRID if gcd(a, b) == 1 and (b > 0 or (a, b) == (1, 0))]
assert len(MARKED) == 24 == 4 * sum(sum(gcd(a, b) == 1 for a in range(1, b + 1)) for b in range(1, H + 1))
assert len({(a / b if b else None) for a, b in MARKED}) == 24
SIDE = [(1, 0), (4, 1), (2, 1), (4, 3)]
TOP = [(3, 4), (0, 1), (-3, 4)]
assert set(SIDE + TOP) <= set(MARKED)


def end(p):
    """The point where the ray of p leaves the square of half side R."""
    m = max(abs(p[0]), abs(p[1]))
    return p[0] * R / m, p[1] * R / m


ALT = ("The integer points (a, b) with entries from -4 to 4 and 24 lines through the origin. On each line one point is marked, "
       "a vector without a common factor. The other integer points are small dots. Seven lines have labels such as (4 : 1) and (0 : 1).")


@figure("g13-prj-opening", size=(FULL, 3.3), alt=ALT)
def opening(c):
    for p in MARKED:
        x, y = end(p)
        c.segment((-x, -y), (x, y), color="light", width=0.5)
    for p in GRID:
        if p in MARKED:
            c.point(p, color="accent", r=2.5)
        else:
            c.point(p, color="muted", r=1.1)
    for places, pos in ((SIDE, "right"), (TOP, "above")):
        for p in places:
            c.label(end(p), f"({p[0]} : {p[1]})", pos=pos, gap=4, size="footnotesize")
