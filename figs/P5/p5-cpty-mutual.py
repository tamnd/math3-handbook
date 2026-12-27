"""P5, Chapter 7, fig:cpty-mutual. The information of three channels as a function of the input law.

The input 1 has the chance p. The program computes I(p, W) from the matrix, checks that the curves are concave, finds
the largest values on a fine grid, and compares them with the capacities of the chapter.
"""

import numpy as np

from mhb.figlib import FULL, figure

SYMMETRIC = np.array([[0.9, 0.1], [0.1, 0.9]])
ERASURE = np.array([[0.4, 0.6, 0.0], [0.0, 0.6, 0.4]])
ZEE = np.array([[1.0, 0.0], [0.5, 0.5]])


def entropy(q):
    q = q[q > 1e-15]
    return float(-(q * np.log2(q)).sum())


def information(p, w):
    law = np.array([1 - p, p])
    return entropy(law @ w) - float(law @ [entropy(r) for r in w])


GRID = np.linspace(0, 1, 201)
CURVES = [[information(p, w) for p in GRID] for w in (SYMMETRIC, ERASURE, ZEE)]
PEAKS = []
for values, place, capacity in zip(CURVES, (0.5, 0.5, 0.4), (0.531, 0.4, np.log2(1.25))):
    k = int(np.argmax(values))
    assert np.isclose(GRID[k], place) and np.isclose(values[k], capacity, atol=5e-5)
    assert np.all(np.diff(values, 2) < 0)
    PEAKS.append((float(GRID[k]), values[k]))

ALT = ("Three concave curves over the chance p from 0 to 1, all 0 at both ends. The curve with the highest peak is "
       "the binary symmetric channel, with a dot at p = 0.5 and the height 0.531. The peak of the erasure channel is "
       "lower, with a dot at p = 0.5 and the height 0.4. The dashed curve of the Z-channel has its dot at p = 0.4 "
       "and the height 0.322, and leans to the left.")


@figure("p5-cpty-mutual", size=(FULL, 2.5), aspect="auto", alt=ALT)
def mutual(c):
    c.axes(0, 1, 0, 0.6, xlabel="p", ylabel="I", xticks=[0, 0.2, 0.4, 0.5, 0.6, 0.8, 1], yticks=[0.2, 0.4, 0.6],
           over=0.04)
    styles = (("accent", 1.2, "solid"), ("ink", 0.8, "solid"), ("accent", 1.2, "dashed"))
    for values, (x, y), (color, width, dash) in zip(CURVES, PEAKS, styles):
        c.helper((x, 0), (x, y))
        c.curve(list(zip(GRID, values)), color=color, width=width, dash=dash)
        c.point((x, y), color=color, r=2.2)
    c.label((0.76, information(0.76, SYMMETRIC)), "\\text{symmetric, } 0.531", pos="above right", size="footnotesize",
            color="accent")
    c.label(PEAKS[1], "\\text{erasure, } 0.4", pos="above", size="footnotesize", gap=4, halo=True)
    c.label((0.4, PEAKS[2][1]), "\\text{Z, } 0.322", pos="below", size="footnotesize", gap=8, color="accent", halo=True)
