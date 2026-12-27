"""P5, Chapter 8, fig:cnvs-fano. The error and the entropy of random laws on four letters.

The laws come from numpy.random.default_rng(8): 600 laws of Dirichlet type, 150 for each of the four parameters 0.15,
0.4, 1 and 4. Rounding errors aside, the program checks that each point lies between the two curves of the caption.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def entropy(p):
    q = np.where(p > 0, p, 1)
    return -(p * np.log2(q)).sum(axis=-1)


def upper(e):
    e = np.asarray(e, dtype=float)
    return entropy(np.stack([1 - e, e / 3, e / 3, e / 3], axis=-1))


assert np.allclose(upper([0.1, 0.3, 0.75]), [0.627, 1.357, 2], atol=6e-4)
rng = np.random.default_rng(8)
LAWS = np.concatenate([rng.dirichlet([a] * 4, 150) for a in (0.15, 0.4, 1, 4)])
ERROR, HEIGHT = 1 - LAWS.max(axis=1), entropy(LAWS)
assert np.allclose(LAWS.sum(axis=1), 1) and ERROR.max() <= 0.75
assert np.all(HEIGHT <= upper(ERROR) + 1e-9) and np.all(HEIGHT >= -np.log2(1 - ERROR) - 1e-9)
GRID = 0.75 * np.linspace(0, 1, 121) ** 2            # more points near 0, where the upper curve is steep

ALT = ("A picture with the error from 0 to 0.75 on the horizontal axis and the entropy from 0 to 2 bits on the "
       "vertical axis. The upper curve rises steeply from 0 and becomes flat at the point 0.75 and 2. The lower "
       "curve rises slowly from 0 to the same point. All the 600 dots lie between the two curves.")


@figure("p5-cnvs-fano", size=(WIDE, 2.7), aspect="auto", alt=ALT)
def fano(c):
    c.axes(0, 0.75, 0, 2, xlabel="e", ylabel="H", xticks=[0.25, 0.5, 0.75], yticks=[0.5, 1, 1.5, 2], over=0.05)
    c.scatter(np.column_stack([ERROR, HEIGHT]), color="muted", r=0.8)
    c.curve(list(zip(GRID, upper(GRID))))
    c.curve(list(zip(GRID, -np.log2(1 - GRID))), color="ink", width=1.0)
    c.label((0.3, float(upper(0.3))), "\\varphi_4(e)", pos="above left", size="footnotesize", gap=4, color="accent")
    c.label((0.5, 1), "\\log \\frac{1}{1 - e}", pos="below right", size="footnotesize", gap=5)
