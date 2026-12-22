"""T2, Chapter 4, fig:ramk-spec. The primes of Z[sqrt(-5)] over 2, 3, 5, 7 and 11 as two sheets above Spec Z.

The program finds the roots of x^2 + 5 modulo p: a double root for 2 and 5, two roots for 3 and 7, none for 11. The
sheets touch over 2 and 5, run apart over 3 and 7, and pass through one large point over 11.
"""

import math

from mhb.figlib import FULL, figure, tint

PRIMES = [2, 3, 5, 7, 11]
ROOTS = {p: [r for r in range(p) if (r * r + 5) % p == 0] for p in PRIMES}
assert ROOTS == {2: [1], 3: [1, 2], 5: [0], 7: [3, 4], 11: []}
assert all((-20) % p == 0 for p in (2, 5)) and all((-20) % p for p in (3, 7, 11))
NAMES = {3: [r"(3, \sqrt{-5} - 1)", r"(3, \sqrt{-5} + 1)"], 7: [r"(7, \sqrt{-5} - 3)", r"(7, \sqrt{-5} + 3)"]}
ONE = {2: r"(2, 1 + \sqrt{-5})", 5: r"(\sqrt{-5})", 11: "(11)"}

ALT = ("Two sheets above the line Spec Z with the points 2, 3, 5, 7 and 11. The sheets touch over 2 and 5 at ringed "
       "points marked e = 2. Over 3 and 7 they are apart and carry two points each. Over 11 they meet in one large "
       "hollow point marked f = 2.")

COL = "accent"
XS = {p: 1.6 * k for k, p in enumerate(PRIMES)}
Y0, H, END = 1.45, 0.42, 7.1


def gap(x):
    return H * abs(math.sin(math.pi * x / 3.2)) if 0 <= x <= XS[11] else 0.0


assert all(gap(XS[p]) < 1e-9 for p in (2, 5, 11)) and all(gap(XS[p]) > 0.4 for p in (3, 7))


@figure("t2-ramk-spec", size=(FULL, 2.3), alt=ALT)
def plot(c):
    c.segment((-0.6, 0), (END, 0), color=tint(COL, 0.45), width=2.0)
    c.label((END, 0), r"\mathbb{Z}", pos="right", size="footnotesize")
    c.label((END, Y0), r"\mathbb{Z}[\sqrt{-5}]", pos="right", size="footnotesize")
    xs = [-0.6 + (END + 0.6) * k / 400 for k in range(401)]
    for s in (1, -1):
        c.curve([(x, Y0 + s * gap(x)) for x in xs], color=tint(COL, 0.55), width=1.0)
    for p in PRIMES:
        x = XS[p]
        c.point((x, 0), str(p), pos="below", color=COL)
        if p in NAMES:
            c.segment((x, 0.12), (x, Y0 - H - 0.32), color=tint(COL, 0.6), width=0.5, dash="dotted")
            for s, name in zip((1, -1), NAMES[p]):
                c.point((x, Y0 + s * H), name, pos="above" if s > 0 else "below", color=COL, size="scriptsize")
            continue
        c.segment((x, 0.12), (x, Y0 - 0.42), color=tint(COL, 0.6), width=0.5, dash="dotted")
        if p == 11:
            c.point((x, Y0), ONE[p], pos="above", color=COL, hollow=True, r=3.4, size="scriptsize", gap=5.5)
        else:
            c.point((x, Y0), ONE[p], pos="above", color=COL, size="scriptsize", gap=6.5)
            c.circle((x, Y0), 0.1, color=COL, width=0.7)
        c.label((x, Y0 - 0.1), "f = 2" if p == 11 else "e = 2", pos="below", size="scriptsize")
