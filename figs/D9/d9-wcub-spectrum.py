"""D9, Chapter 1, fig:wcub-spectrum. The squared Fourier coefficients of Maj5 over the 32 subsets of [5], in rows by size,
as disks whose area is proportional to the square. Checked by brute force over the 32 points: the coefficient is 3/8 on
each set of size 1 and on [5], -1/8 on each set of size 3 and 0 elsewhere, and the rows carry 45/64, 10/64 and 9/64."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from fractions import Fraction  # noqa: E402
from itertools import combinations, product  # noqa: E402
from math import cos, pi, prod, sin, sqrt  # noqa: E402

N = 5
POINTS = list(product((1, -1), repeat=N))


def coef(S):
    return Fraction(sum((1 if sum(x) > 0 else -1) * prod(x[i - 1] for i in S) for x in POINTS), 2**N)


ROWS = [[(S, coef(S) ** 2) for S in combinations(range(1, N + 1), k)] for k in range(N + 1)]
assert [sum(w for _, w in r) for r in ROWS] == [0, Fraction(45, 64), 0, Fraction(10, 64), 0, Fraction(9, 64)]
assert all(coef(S) == Fraction(3, 8) for S, _ in ROWS[1] + ROWS[5])
assert all(coef(S) == Fraction(-1, 8) for S, _ in ROWS[3])

ALT = ("Six rows of small labels, one row for each size of a set from 0 to 5, with 1, 5, 10, 10, 5 and 1 sets. Above "
       "each set of size 1 and above the full set stands a large disk. Above each set of size 3 stands a small disk "
       "with a third of the radius. The rows of size 0, 2 and 4 have no disks.")

RMAX = 0.36       # the radius for the square 9/64
GAP = 1.25        # the distance of two rows


def disk(c, x, y, r):
    pts = [(x + r * cos(2 * pi * t / 48), y + r * sin(2 * pi * t / 48)) for t in range(48)]
    c.region(pts, color="accent", k=0.55)
    c.polygon(pts, color="accent", width=style.CTRL)


@figure("d9-wcub-spectrum", size=(FULL, 3.3), aspect="equal", alt=ALT)
def draw(c):
    for k, row in enumerate(ROWS):
        y = -k * GAP
        c.label((-6.3, y + 0.05), rf"\lvert S \rvert = {k}", pos="right", size="footnotesize")
        for i, (S, w) in enumerate(row):
            x = (i - (len(row) - 1) / 2) * 0.95
            c.label((x, y - 0.12), "".join(map(str, S)) if S else r"\emptyset", pos="below", size="scriptsize")
            if w:
                disk(c, x, y + 0.2, RMAX * sqrt(w / Fraction(9, 64)))
            else:
                c.point((x, y + 0.2), r=0.8, color="muted")
