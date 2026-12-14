"""N1, Chapter 3, fig:cpl-bisection-bw. The halving of intervals in the proof of the Bolzano-Weierstrass theorem.

The bounded sequence a_n = (-1)^n (1/2 + 1/n) lies in I_0 = [-2, 2]. Each row is a copy of the number line with the
first 40 terms as grey ticks. At each step the proof keeps a half of the interval that holds a_n for infinitely many
n, the left half when both qualify; the kept interval I_k is the thick bar. The chosen term a_{n_k} in I_k, with
n_k larger than the index chosen before, is the filled point, labelled with n_k. The intervals close in on -1/2. The
method: the program runs the halving with exact fractions, decides "infinitely many" from the formula (the odd
terms tend to -1/2, the even terms to 1/2), and checks the chosen indices 1, 3, 5, 7, 9.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def a(n):
    return (-1) ** n * (Fraction(1, 2) + Fraction(1, n))


def infinitely_many(lo, hi):
    # the odd terms tend to -1/2 from below, the even terms to 1/2 from above: a closed interval holds infinitely
    # many terms exactly when it holds a limit point and the terms reach it from the side where they come.
    odd = lo < Fraction(-1, 2) <= hi
    even = lo <= Fraction(1, 2) < hi
    return odd or even


I = [(Fraction(-2), Fraction(2))]
for _ in range(5):
    lo, hi = I[-1]
    mid = (lo + hi) / 2
    I.append((lo, mid) if infinitely_many(lo, mid) else (mid, hi))
assert [tuple(map(float, x)) for x in I[1:]] == [(-2, 0), (-1, 0), (-1, -0.5), (-0.75, -0.5), (-0.625, -0.5)]
idx = [0]
for k in range(1, 6):
    lo, hi = I[k]
    idx.append(next(n for n in range(idx[-1] + 1, 10000) if lo <= a(n) <= hi))
assert idx[1:] == [1, 3, 5, 7, 9]
ROWS = 6
DY = 0.5

ALT = ("Six copies of a number line from -2 to 2, one below the other, each with grey tick marks at the terms of a "
       "sequence that crowd near -1/2 and 1/2. A thick bar on each line shows the kept interval: the whole line, "
       "then [-2, 0], [-1, 0], [-1, -1/2], [-3/4, -1/2] and [-5/8, -1/2]. On each line from the second on, one "
       "filled point inside the bar is labelled with its index: 1, 3, 5, 7 and 9.")


@figure("n1-bisection-bw", size=(FULL, 2.6), aspect="auto", alt=ALT)
def bisection(c):
    for k in range(ROWS):
        y = -k * DY
        c.path([(-2.1, y), (2.1, y)], color="muted", width=style.AXIS)
        for n in range(1, 41):
            c.tick((float(a(n)), y), (0, 1), length=2.0, color="muted")
        lo, hi = I[k]
        c.path([(float(lo), y), (float(hi), y)], color="accent", width=style.CURVE * 1.6)
        c.label((-2.15, y), f"I_{k}", pos="left", size="footnotesize")
        if k:
            n = idx[k]
            c.point((float(a(n)), y), r=1.7, color="ink")
            c.label((float(a(n)), y), f"n_{k} = {n}", pos="above", size="scriptsize", gap=2.5)
    for x in (-2, -1, -0.5, 0, 0.5, 1, 2):
        c.tick((x, -(ROWS - 1) * DY), (0, 1), length=3.0)
    for x, t in ((-2, "-2"), (-1, "-1"), (-0.5, "-\\tfrac12"), (0, "0"), (0.5, "\\tfrac12"), (1, "1"), (2, "2")):
        c.label((x, -(ROWS - 1) * DY), t, pos="below", size="footnotesize", gap=3)
