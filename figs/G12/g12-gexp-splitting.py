"""G12, Chapter 2, fig:gexp-splitting.

For A and B with exp A and exp B the turns by 90 degrees about x and y: the angle in degrees between exp(A + B) and the
powers P_h^n and S_h^n with h = 1/n, for n = 1, 2, 4, ..., 64, with logarithmic scales. The grey lines have the slopes -1
and -2 and pass through the last points.

The program checks the angles of the text for n = 1, 2, 4, 8, 16.
"""

import math

import numpy as np

from g12gexpkit import qexp, qlog, qmul
from mhb.figlib import figure

A, B = np.array([math.pi / 2, 0, 0]), np.array([0, math.pi / 2, 0])


def angle(n, symmetric):
    h = 1 / n
    step = qmul(qexp(h * A), qexp(h * B)) if not symmetric else qmul(qmul(qexp(h / 2 * A), qexp(h * B)), qexp(h / 2 * A))
    p = np.array([1.0, 0, 0, 0])
    for _ in range(n):
        p = qmul(p, step)
    return math.degrees(np.linalg.norm(qlog(qmul(p, qexp(-(A + B))))))


NS = [1, 2, 4, 8, 16, 32, 64]
FIRST, SECOND = [angle(n, False) for n in NS], [angle(n, True) for n in NS]
assert [f"{e:.2f}" for e in FIRST[:5]] == ["62.35", "29.18", "14.34", "7.14", "3.57"], FIRST
assert [f"{e:.2f}" for e in SECOND[:5]] == ["18.63", "4.38", "1.08", "0.27", "0.07"], SECOND
LOW = -3
ALT = ("A plot on two logarithmic scales against the number of steps from 1 to 64. The upper points go down from 62 degrees to "
       "about 1 degree, and the lower points from 19 degrees to 0.004 degrees, twice as steeply.")


def at(n, e):
    return (math.log2(n), 0.8 * (math.log10(e) - LOW))


@figure("g12-gexp-splitting", size=(4.5, 2.6), aspect="auto", alt=ALT)
def picture(c):
    ys = range(LOW, 3)
    names = {-3: "0.001^\\circ", -2: "0.01^\\circ", -1: "0.1^\\circ", 0: "1^\\circ", 1: "10^\\circ", 2: "100^\\circ"}
    c.axes(-0.4, 6.3, 0, 4.1, xlabel="n", ylabel="", xticks=[math.log2(n) for n in NS], xticklabels=[str(n) for n in NS],
           yticks=[0.8 * (y - LOW) for y in ys], yticklabels=[names[y] for y in ys], origin=(-0.4, 0), zero="", over=0.25)
    for es, color, p in ((FIRST, "series1", 1), (SECOND, "series2", 2)):
        c.path([at(n, es[-1] * (64 / n) ** p) for n in (1, 64)], color="light", width=0.8)
        c.path([at(n, e) for n, e in zip(NS, es)], color=color, width=0.9, dash="solid" if p == 1 else "dashed")
        for n, e in zip(NS, es):
            c.point(at(n, e), color=color, r=2.0)
    c.label(at(8, FIRST[3]), r"P_h^n, \; h", pos="above right", gap=5, color="series1")
    c.label(at(8, SECOND[3]), r"S_h^n, \; h^2", pos="above right", gap=5, color="series2")
