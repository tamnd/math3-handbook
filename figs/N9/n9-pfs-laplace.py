"""N9, Chapter 11, fig:pfs-laplace. The integral of the heat kernel of R^3 over the times from 0 to T, and its limit.

The substitution s = r/(2 sqrt(t)) gives the value erfc(r/(2 sqrt(T)))/(4 pi r). The program checks this at r = 1 with
the midpoint rule, and the values 0.0576 for T = 4 and 0.0796 = 1/(4 pi) for the limit.
"""

import math

from mhb.figlib import FULL, figure

TIMES = (1 / 16, 1 / 4, 1, 4)


def part(r, big):
    return math.erfc(r / (2 * math.sqrt(big))) / (4 * math.pi * r)


def limit(r):
    return 1 / (4 * math.pi * r)


def rule(r, big, n=20000):
    ts = [big * (i + 0.5) / n for i in range(n)]
    return sum((4 * math.pi * t) ** -1.5 * math.exp(-r * r / (4 * t)) for t in ts) * big / n


assert all(abs(rule(1, big) - part(1, big)) < 1e-8 for big in TIMES)
assert [f"{part(1, big):.4f}" for big in TIMES] == ["0.0004", "0.0125", "0.0382", "0.0576"]
assert f"{limit(1):.4f}" == "0.0796"
TOP = 0.32

ALT = ("Five falling curves against r from 0 to 2. The thick highest one is 1/(4 pi r), with 0.08 at r = 1. The curves "
       "for T = 1/16, 1/4, 1 and 4 lie below it in this order from low to high. Near r = 0 all five go up together, "
       "and the curve for T = 1/16 is almost 0 from r = 0.8 on.")


@figure("n9-pfs-laplace", size=(FULL * 0.8, 2.9), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 2.08, 0, TOP, xlabel="r", ylabel="", xticks=[0.5, 1, 1.5, 2], yticks=[0.1, 0.2, 0.3], over=0.012, zero="")
    for big in TIMES:
        lo, hi = 0.05, 2.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if part(mid, big) > TOP else (lo, mid)
        c.function(lambda r, big=big: part(r, big), lo, 2, n=300, color="series1", width=0.9)
    c.function(limit, 1 / (4 * math.pi * TOP), 2, n=300, color="ink", width=1.9)
    for name, r, y in ((r"T = \frac{1}{16}", 0.31, 0.045), (r"\frac14", 0.47, 0.055), ("1", 0.71, 0.052),
                       ("4", 0.92, 0.054)):
        c.label((r, y), name, pos="center", size="footnotesize", color="series1")
    c.label((0.6, limit(0.6)), r"\Phi = \frac{1}{4\pi r}", pos="above right", size="footnotesize", gap=4)
