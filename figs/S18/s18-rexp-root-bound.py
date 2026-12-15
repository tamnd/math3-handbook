"""S18, Chapter 3, fig:rexp-root-bound (02-rexp-squeeze.md).

Dots at (n, 2^(1/n) - 1) and rings at (n, 1/n) for n = 1 to 10: the bound b^(1/n) - 1 <= (b - 1)/n for b = 2.
"""
from mhb.figlib import FULL, figure

ns = range(1, 11)
dots = [(n, 2 ** (1 / n) - 1) for n in ns]
rings = [(n, 1 / n) for n in ns]
assert all(d[1] <= r[1] + 1e-12 for d, r in zip(dots, rings))
assert dots[0] == (1, 1) and abs(dots[9][1] - 0.0718) < 1e-4


@figure("s18-rexp-root-bound", size=(FULL, 2.2), aspect="auto", alt="For n from 1 to 10, a filled dot at height 2 to the 1 over n, minus 1, and a ring at height 1 over n. At n = 1 both are at 1. For larger n both shrink toward 0, and each dot is at or below its ring.")
def root_bound(c):
    c.axes(0, 10.6, 0, 1.1, xlabel="n", xticks=list(ns), yticks=[0.25, 0.5, 0.75, 1])
    c.points(rings, color="ink", hollow=True, r=2.4)
    c.points(dots, color="accent")
    c.label((3, 1 / 3), r"\tfrac{1}{n}", pos="above right", color="ink")
    c.label((3, dots[2][1]), r"2^{1/n} - 1", pos="below left", color="accent")
