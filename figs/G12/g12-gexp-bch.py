"""G12, Chapter 2, fig:gexp-bch.

The distance between the rotation vector of the product and the partial sums of X * Y, for the degrees 1 to 12, on a
logarithmic scale: turns by 0.3 and 0.4 about x and y (lower), and by 90 degrees (upper).

The program checks the errors 0.0602, 0.00503 and 0.0000307 for the first pair and 0.5120, 0.0599, 0.0040 and 0.000020
for the second one, after the degrees 2, 3, 6 and 12.
"""

import math

import numpy as np

from g12gexpkit import parts, qexp, qlog, qmul
from mhb.figlib import figure

N = 12


def errors(a, b):
    x, y = np.array([a, 0, 0]), np.array([0, b, 0])
    c, z = qlog(qmul(qexp(x), qexp(y))), parts(x, y, N)
    return [float(np.linalg.norm(c - sum(z[:n + 1]))) for n in range(1, N + 1)]


SMALL, LARGE = errors(0.3, 0.4), errors(math.pi / 2, math.pi / 2)
assert [f"{e:.3g}" for e in SMALL[:3]] == ["0.0602", "0.00503", "3.07e-05"], SMALL
assert [f"{LARGE[n - 1]:.4f}" for n in (2, 3, 6)] == ["0.5120", "0.0599", "0.0040"] and f"{LARGE[11]:.6f}" == "0.000020"
LOW = -14
assert min(SMALL) > 10 ** LOW, SMALL
U = 0.5
ALT = ("A plot of errors on a logarithmic scale against the degree from 1 to 12. Both rows of points go down. The upper "
       "one, for the turns by 90 degrees, ends near 10^-5, and the lower one below 10^-10.")


def at(n, e):
    return (n, U * (math.log10(e) - LOW))


@figure("g12-gexp-bch", size=(4.75, 2.6), aspect="auto", alt=ALT)
def picture(c):
    ys = range(LOW, 1, 2)
    c.axes(0.4, 12.4, 0, U * (0.4 - LOW), xlabel="n", ylabel="", xticks=list(range(1, 13)), yticks=[U * (y - LOW) for y in ys],
           yticklabels=[f"10^{{{y}}}" if y else "1" for y in ys], origin=(0.4, 0), zero="", over=0.4)
    for es, color, dash in ((LARGE, "series1", "solid"), (SMALL, "series2", "dashed")):
        c.path([at(n + 1, e) for n, e in enumerate(es)], color=color, width=1.1, dash=dash)
        for n, e in enumerate(es):
            c.point(at(n + 1, e), r=1.8, color=color)
    c.label(at(9, LARGE[8]), r"90^\circ, \; 90^\circ", pos="above right", gap=6, color="series1")
    c.label(at(7, SMALL[6]), r"0.3, \; 0.4", pos="below left", gap=6, color="series2")
