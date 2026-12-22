"""T2, Chapter 11, fig:padl-newton. Base 7 digits of the first Newton approximations to the square root of 2 in Z_7.

The approximations are computed as fractions with x -> x - (x^2 - 2)/(2x). The program checks that the first wrong
digit has the index 1, 2, 4, 8.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

N = 10


def digits(x):
    r = x.numerator * pow(x.denominator, -1, 7 ** N) % 7 ** N
    return [r // 7 ** i % 7 for i in range(N)]


APPROX = [F(3)]
while len(APPROX) < 4:
    x = APPROX[-1]
    APPROX.append(x - (x * x - 2) / (2 * x))
assert APPROX[1:3] == [F(11, 6), F(193, 132)]
root = 3
for k in range(1, N):
    root = next(r for r in range(root, 7 ** (k + 1), 7 ** k) if (r * r - 2) % 7 ** (k + 1) == 0)
ROOT = digits(F(root))
assert ROOT[:8] == [3, 1, 2, 6, 1, 2, 1, 2]
ROWS = [digits(x) for x in APPROX]
GOOD = [next(i for i in range(N) if r[i] != ROOT[i]) for r in ROWS]
assert GOOD == [1, 2, 4, 8]

ALT = ("A table with ten columns of base 7 digits. The rows are the approximations 3, 11/6, 193/132 and "
       f"{APPROX[3]}, and below them the root with the digits {', '.join(map(str, ROOT))}. The first 1, 2, 4 and 8 "
       "cells of the four rows are filled.")


@figure("t2-padl-newton", size=(FULL, 2.1), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.6, 10.1, -5.35, 1.05)
    for i, (x, ds, g) in enumerate(zip(APPROX, ROWS, GOOD)):
        c.polygon([(0, -i), (g, -i), (g, 1 - i), (0, 1 - i)], fill=tint("accent", 0.7), color=None)
        for j, d in enumerate(ds):
            c.label((j + 0.5, 0.5 - i), str(d), pos="center", size="footnotesize", color="ink" if j < g else "muted")
        name = str(x) if x.denominator == 1 else rf"{x.numerator}/{x.denominator}"
        c.label((-0.2, 0.5 - i), name, pos="left", size="footnotesize")
    for i in range(5):
        c.segment((0, 1 - i), (N, 1 - i), color="muted", width=0.5)
    for j in range(N + 1):
        c.segment((j, 1), (j, -3), color="muted", width=0.5)
        c.segment((j, -3.6), (j, -4.6), color="muted", width=0.5)
    for y in (-3.6, -4.6):
        c.segment((0, y), (N, y), color="muted", width=0.5)
    for j, d in enumerate(ROOT):
        c.label((j + 0.5, -4.1), str(d), pos="center", size="footnotesize")
        c.label((j + 0.5, -4.7), rf"7^{{{j}}}", pos="below", size="scriptsize", color="muted")
    c.label((-0.2, -4.1), r"\sqrt2", pos="left", size="footnotesize")
