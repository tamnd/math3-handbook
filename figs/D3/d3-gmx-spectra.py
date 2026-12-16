"""D3, Chapter 10, fig:gmx-spectra. The spectra of K_5, K_{2,3}, C_6, P_5, Q_3 and the Petersen graph, each on a
line from -3 to 4.

The method: the program builds each adjacency matrix, finds its eigenvalues with numpy, rounds them, and stacks the
dots of an eigenvalue of multiplicity m in m rows. It checks that every eigenvalue lies in [-3, 4] and that the
largest eigenvalue of each regular graph is its degree.
"""

import os
import sys
from itertools import combinations, product

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import petersen  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402


def matrix(n, edges):
    a = np.zeros((n, n))
    for u, v in edges:
        a[u, v] = a[v, u] = 1
    return a


CUBE = [(u, v) for u, v in combinations(range(8), 2) if bin(u ^ v).count("1") == 1]
GRAPHS = [
    ("K_5", matrix(5, combinations(range(5), 2)), 4),
    ("K_{2,3}", matrix(5, product(range(2), range(2, 5))), None),
    ("C_6", matrix(6, [(i, (i + 1) % 6) for i in range(6)]), 2),
    ("P_5", matrix(5, [(i, i + 1) for i in range(4)]), None),
    ("Q_3", matrix(8, CUBE), 3),
    (r"\mathrm{Petersen}", matrix(10, petersen()[1]), 3),
]
SPECTRA = []
for name, a, deg in GRAPHS:
    ev = np.round(np.linalg.eigvalsh(a), 6) + 0.0
    assert -3 - 1e-9 <= ev.min() and ev.max() <= 4 + 1e-9
    if deg is not None:
        assert (a.sum(axis=1) == deg).all() and abs(ev.max() - deg) < 1e-9
    vals, mult = np.unique(ev, return_counts=True)
    SPECTRA.append((name, list(zip(vals.tolist(), mult.tolist()))))
assert dict(SPECTRA)["K_5"] == [(-1.0, 4), (4.0, 1)]
assert dict(SPECTRA)[r"\mathrm{Petersen}"] == [(-2.0, 4), (1.0, 5), (3.0, 1)]

ALT = ("Six horizontal lines, one under the other, each with ticks from -3 to 4 and the name of a graph at its "
       "left: K5, K2,3, C6, P5, Q3 and Petersen. On each line, colored dots mark the eigenvalues, and an eigenvalue "
       "with multiplicity m has m dots stacked above the line.")

DY = 0.13


@figure("d3-gmx-spectra", size=(4.25, 3.3), alt=ALT)
def spectra(c):
    for i, (name, vm) in enumerate(SPECTRA):
        y = -1.0 * i
        c.segment((-3.2, y), (4.2, y), color="muted", width=style.CONSTR)
        for x in range(-3, 5):
            c.segment((x, y - 0.06), (x, y + 0.06), color="muted", width=style.CONSTR)
            if i == len(SPECTRA) - 1:
                c.label((x, y - 0.06), str(x), pos="below", size="footnotesize")
        c.label((-3.4, y + 0.15), name, pos="left")
        for v, m in vm:
            for k in range(m):
                c.point((v, y + 0.1 + k * DY), color="ink" if i == 5 else f"series{i + 1}", r=2.0)
