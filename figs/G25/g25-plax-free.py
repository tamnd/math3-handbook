"""G25, Chapter 1, fig:plax-free. Stages 1 to 4 of the free completion of four points.

The picture uses four points of the usual plane, with D inside the triangle A B C. The program computes the common points
of the usual lines and checks that they are different points, in the same places of the list as the elements of the free
completion: six lines at stage 1, three points at stage 2, three lines at stage 3 and six points at stage 4.
"""

from fractions import Fraction as F
from itertools import combinations

from mhb.figlib import FULL, figure

A, B, C = (F(0), F(0)), (F(3), F(0)), (F(6, 5), F(19, 10))
W = (1, 2, 4)
D = tuple((W[0] * A[k] + W[1] * B[k] + W[2] * C[k]) / 7 for k in range(2))


def line(p, q):
    return (p[1] - q[1], q[0] - p[0], p[0] * q[1] - q[0] * p[1])


def meet(s, t):
    d = s[0] * t[1] - s[1] * t[0]
    return ((s[1] * t[2] - s[2] * t[1]) / d, (s[2] * t[0] - s[0] * t[2]) / d)


def on(p, s):
    return s[0] * p[0] + s[1] * p[1] + s[2] == 0


FOUR = [A, B, C, D]
OLD = [line(p, q) for p, q in combinations(FOUR, 2)]              # AB, AC, AD, BC, BD, CD
E = [meet(OLD[0], OLD[5]), meet(OLD[1], OLD[4]), meet(OLD[2], OLD[3])]
assert len(set(FOUR + E)) == 7
NEW = [line(p, q) for p, q in combinations(E, 2)]
assert len(set(NEW)) == 3 and not on(E[2], NEW[0])
LAST = []
for h in NEW:
    miss = [s for s in OLD if not any(on(e, h) and on(e, s) for e in E)]
    assert len(miss) == 2
    LAST += [meet(h, s) for s in miss]
assert len(set(FOUR + E + LAST)) == 13
ALT = ("Four panels. Stage 1 has four black points and six coloured lines through them. Stage 2 has three new white "
       "points where opposite lines meet. Stage 3 has three thick lines through the white points. Stage 4 has two new "
       "points on each thick line, where it meets two of the first six lines.")


def pt(p):
    return (float(p[0]), float(p[1]))


def draw(cv, s, pts, **kw):
    """The part of the line s between the outermost of the given points on it, and a little more."""
    q = sorted(pt(p) for p in pts if on(p, s))
    (x0, y0), (x1, y1) = q[0], q[-1]
    n = 0.1 / ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    cv.segment((x0 - n * (x1 - x0), y0 - n * (y1 - y0)), (x1 + n * (x1 - x0), y1 + n * (y1 - y0)), **kw)


@figure("g25-plax-free", size=(FULL * 0.95, 3.5), panels=4, cols=2, share=False, alt=ALT)
def plot(*panels):
    for n, cv in enumerate(panels, start=1):
        have = FOUR + (E if n >= 2 else []) + (LAST if n >= 4 else [])
        for s in OLD:
            draw(cv, s, have, color="accent" if n == 1 else "muted", width=0.9 if n == 1 else 0.7)
        if n >= 3:
            for h in NEW:
                draw(cv, h, have, color="accent" if n == 3 else "ink", width=1.7)
        for p in FOUR:
            cv.point(pt(p), r=1.7)
        if n >= 2:
            for p in E:
                cv.point(pt(p), r=2.1, hollow=True, color="accent" if n == 2 else "ink")
        if n >= 4:
            for p in LAST:
                cv.point(pt(p), r=1.9, color="accent")
        cv.label(pt(A), f"stage {n}", pos="above left" if n < 4 else "left", size="footnotesize", math=False, gap=6.0)
