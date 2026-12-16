"""D2, Chapter 9, fig:mob-product. The Möbius function on the product of the chains C_3 and C_2.

The method: the program computes mu((0, 0), (i, j)) on the grid {0, ..., 3} x {0, 1, 2} by the recursion, and checks
that it equals mu(0, i) mu(0, j), where mu(0, 0) = 1, mu(0, 1) = -1 and mu(0, i) = 0 for i >= 2 on a chain. The point
(i, j) is the divisor 2^i 3^j of 72, drawn at x = j - i, y = i + j.
"""

from mhb.figlib import FULL, figure, style

PTS = [(i, j) for i in range(4) for j in range(3)]
MU = {}
for i, j in sorted(PTS, key=sum):
    MU[(i, j)] = 1 if (i, j) == (0, 0) else -sum(MU[(a, b)] for a, b in PTS if a <= i and b <= j and (a, b) != (i, j))


def chain(i):
    return [1, -1][i] if i < 2 else 0


assert all(MU[(i, j)] == chain(i) * chain(j) for i, j in PTS)
assert sum(1 for v in MU.values() if v) == 4

ALT = ("A grid of 4 by 3 points drawn as a diamond, the divisors of 72, with the point (0, 0) at the bottom. Each "
       "point carries the value of the Möbius function from the bottom. The bottom has 1, its two upper neighbours "
       "have minus 1, the point above both has 1, and all other points have 0. The four points with a value other "
       "than 0 are coloured.")


def where(i, j):
    return (0.7 * (j - i), 0.7 * (i + j))


@figure("d2-mob-product", size=(FULL * 0.55, 2.2), alt=ALT)
def product(c):
    for i, j in PTS:
        for a, b in ((i + 1, j), (i, j + 1)):
            if (a, b) in MU:
                c.segment(where(i, j), where(a, b), color="muted", width=style.CTRL)
    for (i, j), v in MU.items():
        col = "series1" if v > 0 else "series2" if v < 0 else "muted"
        c.circle(where(i, j), 0.19, color=col, width=style.VECTOR,
                 fill=f"{col}!20" if v else "white")
        c.label(where(i, j), str(v), pos="center", size="scriptsize", color="ink" if v else "muted")
