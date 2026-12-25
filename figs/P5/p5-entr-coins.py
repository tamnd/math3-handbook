"""P5, Chapter 1, fig:entr-coins. The tree of fair flips for the law with the chances 1/3 for a and 2/3 for b.

The leaf at the depth k has the letter whose binary digit at the place k is 1. The program computes the digits, checks
that each depth has exactly one leaf, and checks the mean number of flips 2.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

SHOWN = 6


def digits(p, n):
    """The first n binary digits of p after the point."""
    out = []
    for _ in range(n):
        p *= 2
        out.append(int(p))
        p -= out[-1]
    return out


A, B = digits(F(1, 3), 60), digits(F(2, 3), 60)
assert all(a + b == 1 for a, b in zip(A, B))
assert A[:6] == [0, 1, 0, 1, 0, 1] and B[:6] == [1, 0, 1, 0, 1, 0]
assert abs(sum(F(k + 1, 2 ** (k + 1)) for k in range(60)) - 2) < 1e-15

ALT = ("A path of round nodes goes to the right without end. From each node a branch goes down to a box with a letter: "
       "b, a, b, a, b, a at the depths 1 to 6. Two rows of digits below give 0, 1, 0, 1, 0, 1 for a and "
       "1, 0, 1, 0, 1, 0 for b.")


@figure("p5-entr-coins", size=(0.85 * FULL, 2.1), alt=ALT)
def coins(c):
    for k in range(SHOWN):
        c.segment((k, 0), (k + 1, 0), width=0.8)
        c.segment((k, 0), (k + 1, -0.8), width=0.8)
    c.segment((SHOWN, 0), (SHOWN + 0.6, 0), width=0.8, dash="dotted")
    for k in range(SHOWN):
        c.circle((k, 0), 0.12, fill="white", color="accent", width=1.2)
        x = k + 1
        c.rounded_rect(x - 0.2, -1.02, x + 0.2, -0.62, 0.05, fill=tint("accent", 0.6 if A[k] else 0.9),
                       color="accent")
        c.label((x, -0.82), "a" if A[k] else "b", pos="center")
        for y, row in ((-1.45, A), (-1.85, B)):
            c.label((x, y), str(row[k]), pos="center", color="ink" if row[k] else "muted")
    c.label((-0.15, -1.45), r"\tfrac13 = 0.", pos="right", gap=0)
    c.label((-0.15, -1.85), r"\tfrac23 = 0.", pos="right", gap=0)
    for y in (-1.45, -1.85):
        c.label((SHOWN + 0.5, y), r"\ldots", pos="center")
