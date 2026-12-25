"""A7, Chapter 5, fig:intx-gaussian. Spec Z[i] over Spec Z as a double cover, over 2, 3, 5, 7, 11 and 13.

Two sheets run above the line Spec Z. They touch over 2, where x^2 + 1 = (x + 1)^2 modulo 2 and (2) = (1 + i)^2.
Over 3, 7 and 11, where x^2 + 1 has no root, they pass through one large point (p) with residue field F_{p^2}. Over
5 and 13 they carry two points. The program finds the roots of x^2 + 1 modulo p and the Gaussian primes of norm p.
"""

import math

from mhb.figlib import WIDE, figure, tint

PRIMES = [2, 3, 5, 7, 11, 13]


def roots(p):
    return [r for r in range(p) if (r * r + 1) % p == 0]


ROOTS = {p: roots(p) for p in PRIMES}
assert ROOTS == {2: [1], 3: [], 5: [2, 3], 7: [], 11: [], 13: [5, 8]}
INERT = [p for p in PRIMES if not ROOTS[p]]
assert INERT == [3, 7, 11] and all(p % 4 == 3 for p in INERT)
SPLIT = [p for p in PRIMES if len(ROOTS[p]) == 2]
assert SPLIT == [5, 13] and all(p % 4 == 1 for p in SPLIT)
assert all(a * a + b * b == 5 for a, b in ((2, 1), (2, -1))) and all(a * a + b * b == 13 for a, b in ((3, 2), (3, -2)))
assert (1 + 1j) ** 2 == 2j   # (1 + i)^2 = 2i, a unit times 2
NAMES = {5: ["(2 + i)", "(2 - i)"], 13: ["(3 + 2i)", "(3 - 2i)"]}

ALT = ("Two curved sheets above a line labeled Spec Z with points 2, 3, 5, 7, 11 and 13. The sheets touch over 2 at a "
       "ringed dot labeled (1 + i). Over 3, 7 and 11 they meet in a large hollow dot labeled (3), (7) and (11). Over 5 "
       "they are apart and carry dots labeled (2 + i) and (2 - i); over 13, dots labeled (3 + 2i) and (3 - 2i).")

COL = "accent"
XS = {p: 0.6 + 1.0 * k for k, p in enumerate(PRIMES)}
Y0 = 1.3


def gap(x):
    """Half the distance between the sheets: zero over 2, 3, 7 and 11, positive over 5 and 13."""
    knots = [XS[2], XS[3], XS[7], XS[11], XS[13] + 0.9]
    heights = [0.2, 0.42, 0.0, 0.42]
    if x <= XS[2]:
        return 0.0
    for (a, b), h in zip(zip(knots, knots[1:]), heights):
        if a <= x <= b:
            t = (x - a) / (b - a)
            s = math.sin(math.pi * t)
            return h * (s * t if a == XS[2] else s) if h else 0.0
    return 0.0


assert gap(XS[2]) == 0 and abs(gap(XS[3])) < 1e-9 and abs(gap(XS[7])) < 1e-9 and abs(gap(XS[11])) < 1e-9
assert gap(XS[5]) > 0.3 and gap(XS[13]) > 0.3


@figure("a7-intx-gaussian", size=(WIDE * 1.15, 2.1), alt=ALT)
def gaussian(c):
    c.segment((0.1, 0.0), (XS[13] + 0.9, 0.0), color=tint(COL, 0.45), width=2.0)
    c.label((XS[13] + 0.9, 0.0), r"\operatorname{Spec}\mathbb{Z}", pos="right", size="footnotesize")
    xs = [XS[2] - 0.4 + k * (XS[13] + 1.3 - XS[2]) / 300 for k in range(301)]
    for sign in (1, -1):
        c.curve([(x, Y0 + sign * gap(x)) for x in xs], color=tint(COL, 0.55), width=1.0)
    c.label((XS[13] + 0.9, Y0), r"\operatorname{Spec}\mathbb{Z}[i]", pos="right", size="footnotesize")
    for p in PRIMES:
        x = XS[p]
        c.point((x, 0.0), str(p), pos="below", color=COL)
        c.segment((x, 0.2), (x, Y0 - 0.55), color=tint(COL, 0.75), width=0.5, dash="dotted")
        if p == 2:
            c.point((x, Y0), "(1 + i)", pos="above", color=COL, size="scriptsize")
            c.circle((x, Y0), 0.1, color=COL, width=0.7)
        elif p in INERT:
            c.point((x, Y0), f"({p})", pos="above", color=COL, hollow=True, r=3.4, size="scriptsize", gap=5.5)
        else:
            for sign, name in zip((1, -1), NAMES[p]):
                c.point((x, Y0 + sign * gap(x)), name, pos="above" if sign > 0 else "below", color=COL,
                        size="scriptsize")
