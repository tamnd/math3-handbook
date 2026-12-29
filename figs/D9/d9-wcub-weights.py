"""D9, Chapter 1, fig:wcub-weights. The weights W^0, ..., W^5 of four functions on five bits: the dictator x_1, the parity
chi_[5], AND_5 and Maj_5, computed by brute force from the coefficients. Checked: each list has the sum 1, AND_5 has
225/256 at level 0 and 5, 10, 10, 5, 1 times 1/256 above it, and Maj_5 has 45/64, 10/64 and 9/64 at the levels 1, 3, 5."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402

from fractions import Fraction  # noqa: E402
from itertools import combinations, product  # noqa: E402
from math import prod  # noqa: E402

N = 5
POINTS = list(product((1, -1), repeat=N))


def weights(f):
    w = [Fraction(0)] * (N + 1)
    for k in range(N + 1):
        for S in combinations(range(N), k):
            c = Fraction(sum(f(x) * prod(x[i] for i in S) for x in POINTS), 2**N)
            w[k] += c * c
    return w


FUNCS = [(r"x_1", lambda x: x[0]), (r"\chi_{[5]}", lambda x: prod(x)),
         (r"\mathrm{AND}_5", lambda x: -1 if all(t == -1 for t in x) else 1),
         (r"\mathrm{Maj}_5", lambda x: 1 if sum(x) > 0 else -1)]
W = [weights(f) for _, f in FUNCS]
assert all(sum(w) == 1 for w in W)
assert W[0] == [0, 1, 0, 0, 0, 0] and W[1] == [0, 0, 0, 0, 0, 1]
assert W[2] == [Fraction(225, 256)] + [Fraction(m, 256) for m in (5, 10, 10, 5, 1)]
assert W[3] == [0, Fraction(45, 64), 0, Fraction(10, 64), 0, Fraction(9, 64)]

ALT = ("Four small bar charts side by side, each with the levels 0 to 5 on its axis and a scale from 0 to 1. The "
       "dictator has one full bar at level 1, and the parity one full bar at level 5. AND has a tall bar at level 0 "
       "and five low bars. The majority has a tall bar at level 1 and two low bars at the levels 3 and 5.")


@figure("d9-wcub-weights", size=(FULL, 1.9), panels=4, aspect="auto", alt=ALT)
def draw(*cs):
    for i, (c, (name, _), w) in enumerate(zip(cs, FUNCS, W)):
        c.axes(-0.7, 5.7, 0, 1.0, xlabel="k", ylabel="", xticks=range(6), yticks=[0, 0.5, 1] if i == 0 else [],
               origin=(-0.7, 0), over=0)
        for k, v in enumerate(w):
            if v:
                box = [(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, float(v)), (k - 0.35, float(v))]
                c.region(box, color="accent", k=0.45)
                c.polygon(box, color="ink", width=style.CTRL)
        c.label((2.5, 1.12), name, pos="above", size="footnotesize")
