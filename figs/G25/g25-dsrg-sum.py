"""G25, Chapter 2, fig:dsrg-sum. The sum of A = (0, 2) and B = (0, -1) with two helping points, in the usual plane and in
Moulton's plane.

The program draws eq:dsrg-sum for P = (1, 0) and P' = (-1, 0) in both planes. In Moulton's plane a line of slope m < 0
above the x-axis has the slope m/2 below it. The program checks the points S of ex:dsrg-moulton-sum: (0, 1) three times,
and (0, 0) for P' in Moulton's plane.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure

A, B = F(2), F(-1)


def psi(y, bend):
    return 2 * y if bend and y < 0 else F(y)


def slope(p, q, bend):
    """The slope of the line through p and q, for a line that goes down the slope above the x-axis."""
    straight = F(q[1] - p[1]) / (q[0] - p[0])
    if straight >= 0 or not bend:
        return straight, False
    return F(psi(q[1], True) - psi(p[1], True)) / (q[0] - p[0]), True


def at(p, m, bent, x):
    """The height at x of the line of slope m through p."""
    y = psi(p[1], bent) + m * (x - p[0])
    return y / 2 if bent and y < 0 else y


def total(px, bend):
    p, q = (F(px), F(0)), (F(px), A)
    m, bent = slope(p, (F(0), B), bend)
    return p, q, m, bent, at(q, m, bent, F(0))


assert [total(px, bend)[4] for bend in (False, True) for px in (1, -1)] == [1, 1, 1, 0]
assert at((F(-1), F(0)), *total(-1, True)[2:4], F(0)) == B

ALT = ("Two panels with a vertical line m and the points O at height 0, A at height 2 and B at height -1 on it. Left: a "
       "helping point P at the right and P' at the left, with vertical lines from them up to Q and Q' at height 2. The "
       "parallel through Q to PB and the parallel through Q' to P'B meet m in the same point S at height 1. Right: the "
       "same drawing, but the lines from P' bend at the horizontal axis, and the parallel through Q' meets m in O, which "
       "is now also S'.")


@figure("g25-dsrg-sum", size=(FULL * 0.95, 2.7), panels=2, alt=ALT)
def plot(a, b):
    for c, bend in ((a, False), (b, True)):
        c.segment((-2.0, 0), (2.0, 0), color="muted", width=0.7)
        c.segment((-1.6, 2), (1.6, 2), color="muted", width=0.7)
        c.segment((0, -1.7), (0, 2.7), width=1.3)
        c.label((0, 2.7), "m", pos="above")
        for px, color in ((1, "ink"), (-1, "accent")):
            p, q, m, bent, s = total(px, bend)
            c.segment((px, -0.35), (px, 2.35), color=color, width=0.8)
            for start in (p, q):
                xs = [F(px) * k / 40 for k in range(-26, 53)]
                xs = [x for x in xs if -1.6 <= at(start, m, bent, x) <= 2.5]
                if bent:
                    xs = sorted(set(xs) | {start[0] - psi(start[1], True) / m})
                c.path([(float(x), float(at(start, m, bent, x))) for x in xs], color=color, width=1.0)
            c.point((px, 0), "P" if px > 0 else "P'", pos="below right" if px > 0 else "below left", color=color, r=2.0)
            c.point((px, 2), "Q" if px > 0 else "Q'", pos="below right" if px > 0 else "below left", color=color, r=2.0)
        c.point((0, 0), "O" if not bend else "O = S'", pos="below right" if not bend else "above right", r=2.0)
        c.point((0, 2), "A", pos="above right", r=2.0)
        c.point((0, -1), "B", pos="right", r=2.0)
        c.point((0, 1), "S", pos="right", r=2.0)
        c.view(-2.2, 2.2, -1.9, 2.9)
