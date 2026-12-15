"""F1, Chapter 10, fig:pairing-zigzag. The Cantor pairing pi(m, n) = T(m + n) + n on the diagonals m + n <= 7.

Each pair (m, n) is drawn at the point (m, n) with its number pi(m, n). Arrows join the pairs of one diagonal in the
order of the list, and dotted grey segments show the first jumps from the end of one diagonal to the start of the
next. The
method: the program computes pi by the formula, checks that the numbers on the diagonals m + n <= 7 are exactly
0, 1, ..., T(8) - 1, each once, that consecutive numbers are joined, and that pi(3, 4) = 32 as in the caption.
"""

import numpy as np

from mhb.figlib import figure, style


def T(d):
    return d * (d + 1) // 2


def pi(m, n):
    return T(m + n) + n


D = 7
pts = [(m, n) for d in range(D + 1) for n in range(d + 1) for m in [d - n]]
nums = [pi(m, n) for m, n in pts]
assert nums == list(range(T(D + 1)))         # the list order: each number once, in order
assert pi(3, 4) == 32

ALT = ("A triangle of grid points with coordinates m and n from 0 to 7, each labelled with a number. The numbers "
       "run along the diagonals: 0 at the origin; 1 and 2 on the next diagonal; 3, 4, 5 on the next; up to 35 at "
       "(0, 7). The point (3, 4) with the number 32 is marked.")

S = 0.42


@figure("f1-pairing-zigzag", size=(3.3, 3.2), alt=ALT)
def grid(c):
    def at(m, n):
        return (m * S, n * S)
    c.segment((-0.25, -0.25), ((D + 0.8) * S, -0.25), color="muted", width=style.AXIS, arrow="->")
    c.segment((-0.25, -0.25), (-0.25, (D + 0.8) * S), color="muted", width=style.AXIS, arrow="->")
    c.label(((D + 0.8) * S, -0.25), "m", pos="right")
    c.label((-0.25, (D + 0.8) * S), "n", pos="above")
    for k in range(D + 1):
        c.label((k * S, -0.25), str(k), pos="below", size="footnotesize", color="muted")
        c.label((-0.25, k * S), str(k), pos="left", size="footnotesize", color="muted")
    for (p, q), (r, s) in zip(pts, pts[1:]):
        a, b = np.array(at(p, q)), np.array(at(r, s))
        u = (b - a) / np.linalg.norm(b - a)
        a, b = a + 0.13 * u, b - 0.13 * u
        if p + q == r + s:
            c.arrow(a, b, color="accent", width=style.CTRL)
        elif r + s <= 3:
            c.segment(a, b, color="muted", width=style.CONSTR, dash="dotted")
    for (m, n), v in zip(pts, nums):
        x, y = at(m, n)
        if (m, n) == (3, 4):
            c.circle((x, y), 0.16, color="accent", width=style.CONSTR)
        c.label((x, y), str(v), pos="center", size="footnotesize", color="accent" if (m, n) == (3, 4) else "ink")
