"""D7, Chapter 7, fig:sunf-inequality. The quotient h(x^2) / (x h(x)) on (0, 1). Checked on a grid of 9999 points: it is
at least phi, the smallest value is at the grid point next to 1/phi, and it is near 2 at both ends."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import FULL, figure, style  # noqa: E402


def h(x):
    return -x * math.log2(x) - (1 - x) * math.log1p(-x) / math.log(2)


def q(x):
    return h(x * x) / (x * h(x))


PHI = (1 + math.sqrt(5)) / 2
LAM = 1 / PHI
GRID = [k / 10000 for k in range(1, 10000)]
assert all(q(x) >= PHI - 1e-12 for x in GRID)
assert abs(q(LAM) - PHI) < 1e-12 and abs(min((q(x), x) for x in GRID)[1] - LAM) < 1e-4
assert 1.9 < q(1e-12) < 2 and 1.9 < q(1 - 1e-9) < 2

ALT = ("A graph over the interval from 0 to 1. It falls from the height 2 at the left end to the golden ratio 1.618 at "
       "the point 0.618, where it touches a dashed level line, and rises to 2 at the right end.")


@figure("d7-sunf-inequality", size=(3.6, 2.4), aspect="auto", alt=ALT)
def draw(c):
    y0 = 1.5
    c.axes(0, 1, y0, 2, xlabel="x", ylabel="", xticks=[0, LAM, 1], xticklabels=["0", r"\lambda", "1"],
           yticks=[y0, PHI, 2], yticklabels=["1.5", r"\varphi", "2"], origin=(0, y0), over=0.05, zero="")
    c.segment((0, 2), (1, 2), color="muted", width=style.CTRL, dash="dashed")
    c.segment((0, PHI), (1, PHI), color="muted", width=style.CTRL, dash="dashed")
    c.helper((LAM, y0), (LAM, PHI))
    ts = [1 / (1 + math.exp(-s / 10)) for s in range(-300, 301)]
    c.curve([(0, 2)] + [(t, q(t)) for t in ts if t < 1 - 1e-12] + [(1, 2)])
    c.point((LAM, PHI), color="accent")
    c.point((0, 2), hollow=True)
    c.point((1, 2), hollow=True)
