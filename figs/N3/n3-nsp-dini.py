"""N3, Chapter 7, fig:nsp-dini.

Dini's theorem at work: f_n(x) = (1 + x/n)^n on [0, 1] for n = 1, 2, 4 and 8, under the limit e^x. At each x the
values increase with n, and the limit is continuous, so the convergence is uniform on the compact set [0, 1]. The
largest error is at x = 1, where it is e - 2 = 0.718, e - 2.25 = 0.468, e - 2.441 = 0.277 and e - 2.566 = 0.152.

The method: the program checks on a grid that f_n <= f_{2n} <= e^x, and that the largest error is at x = 1 with
the values of the caption.
"""

import math

from mhb.figlib import FULL, figure

XS = [i / 400 for i in range(401)]
NS = (1, 2, 4, 8)


def fn(n):
    return lambda x: (1 + x / n) ** n


for n in NS:
    assert all(fn(n)(x) <= fn(2 * n)(x) + 1e-15 <= math.exp(x) + 2e-15 for x in XS)
    errs = [math.exp(x) - fn(n)(x) for x in XS]
    assert errs.index(max(errs)) == 400
ERR = {1: 0.718, 2: 0.468, 4: 0.277, 8: 0.152}
for n, e in ERR.items():
    assert abs(math.e - fn(n)(1) - e) < 5e-4
K = 2.0
COLS = ("series2", "series3", "series4", "series5")
ALT = ("Axes with x from 0 to 1 and y from 1 to e. The graph of e^x is drawn thick. Below it four curves start at "
       "the point (0, 1): a straight line for n = 1, and then curves that climb closer and closer to e^x for n = 2, "
       "4 and 8. Each curve lies above the one before.")


@figure("n3-nsp-dini", size=(FULL * 0.6, 2.1), alt=ALT)
def dini(c):
    c.view(-0.25, K + 0.45, 0.75, 2.95)
    c.axes(0, K * 1.03, 0.9, 2.78, xticks=(K,), xticklabels=("1",), yticks=(1, 2, math.e),
           yticklabels=("1", "2", "e"), origin=(0, 0.9), zero="", over=0.06)
    c.curve([(K * x, math.exp(x)) for x in XS], color="series1", width=1.4)
    for n, col in zip(NS, COLS):
        c.curve([(K * x, fn(n)(x)) for x in XS], color=col, width=0.8)
        c.label((K, fn(n)(1)), f"f_{n}", pos="right", size="scriptsize", color=col)
    c.label((K, math.e), "e^x", pos="right", size="scriptsize", color="series1")
