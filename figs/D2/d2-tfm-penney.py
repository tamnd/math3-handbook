"""D2, Chapter 6, fig:tfm-penney. The best reply to each pattern of length 3 in Penney's game.

The method: for each pattern A the program computes Conway's odds (AA - AB) : (BB - BA) for each B, takes the B with
the best odds, and checks that it is (not b) a b for A = abc. It checks the odds against the exact chances, found by
following the last three flips of a fair coin until one pattern appears, and checks that the replies to 001, 100, 110
and 011 form a cycle.
"""

import math
from fractions import Fraction
from itertools import product

from mhb.figlib import WIDE, figure, style, tint

PATS = ["".join(p) for p in product("01", repeat=3)]


def conway(a, b):
    return sum(2 ** (m - 1) for m in range(1, 4) if a[-m:] == b[:m])


def odds(a, b):
    return Fraction(conway(a, a) - conway(a, b), conway(b, b) - conway(b, a))


def exact(a, b):
    """The chance that b appears before a: solve the linear equations of the chain of the last three flips, then
    average over the eight equally likely first windows."""
    states = PATS
    idx = {s: i for i, s in enumerate(states)}
    n = len(states)
    M = [[Fraction(0)] * (n + 1) for _ in range(n)]
    for s in states:
        i = idx[s]
        M[i][i] = Fraction(1)
        if s == b:
            M[i][n] = Fraction(1)
        elif s != a:
            for x in "01":
                M[i][idx[s[1:] + x]] -= Fraction(1, 2)
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col] / M[col][col]
                M[r] = [x - fac * y for x, y in zip(M[r], M[col])]
    return sum(M[idx[s]][n] / M[idx[s]][idx[s]] for s in states) / 8


BEST = {}
for a in PATS:
    b = max((x for x in PATS if x != a), key=lambda x: odds(a, x))
    o = odds(a, b)
    p = exact(a, b)
    assert p / (1 - p) == o
    assert b == ("1" if a[1] == "0" else "0") + a[:2]
    BEST[a] = (b, o)
CYCLE = ["001", "100", "110", "011"]
assert all(BEST[CYCLE[i]][0] == CYCLE[(i + 1) % 4] for i in range(4))

ALT = ("The four patterns 001, 100, 110 and 011 at the corners of a square, with coloured arrows 001 to 100, 100 to "
       "110, 110 to 011 and 011 to 001, each from a pattern to its best reply, labelled with the odds. The other "
       "four patterns sit outside: 000 points to 100 with odds 7 to 1, 010 to 001 with 2 to 1, 101 to 110 with 2 to "
       "1, and 111 to 011 with 7 to 1.")

POS = {"001": (0, 1), "100": (1, 1), "110": (1, 0), "011": (0, 0),
       "010": (-1.25, 1), "000": (2.25, 1), "101": (2.25, 0), "111": (-1.25, 0)}


def fmt(o):
    return f"{o.numerator} : {o.denominator}"


@figure("d2-tfm-penney", size=(4.75, 2.0), alt=ALT)
def penney(c):
    s = 1.6
    P = {k: (s * x, s * y) for k, (x, y) in POS.items()}
    for k, p in P.items():
        c.rounded_rect(p[0] - 0.38, p[1] - 0.2, p[0] + 0.38, p[1] + 0.2, 0.08, color="ink",
                       fill=tint("accent", 0.85) if k in CYCLE else "white", width=style.VECTOR)
        c.label(p, k, pos="center", math=False)
    for a, (b, o) in BEST.items():
        pa, pb = P[a], P[b]
        dx, dy = pb[0] - pa[0], pb[1] - pa[1]
        L = math.hypot(dx, dy)
        ux, uy = dx / L, dy / L
        ra = 0.42 if abs(ux) > 0.5 else 0.24
        start = (pa[0] + ra * ux, pa[1] + ra * uy)
        end = (pb[0] - ra * ux, pb[1] - ra * uy)
        col = "accent" if a in CYCLE else "ink"
        c.arrow(start, end, color=col)
        mid = ((start[0] + end[0]) / 2, (start[1] + end[1]) / 2)
        horiz = abs(uy) < 0.5
        c.label(mid, fmt(o), pos="above" if horiz else "right", color=col, size="footnotesize", math=False)
