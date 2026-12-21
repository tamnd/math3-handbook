"""C5, Chapter 12, fig:mcp-path. Soft-impute along the 14 penalties lam_max 0.7^j of the path, with warm starts, for
the centred digits with the entries hidden by the mask of seed 12 at the fraction 1/2. The curves are the root mean
square errors on the observed and on the hidden entries, against lam on a log scale, and the dashed line is the
error of the column means on the hidden entries. The program checks the ranks 4, 16 and 57, the hidden errors
4.014, 3.412 and 3.171, the observed error 0.066 at the last penalty and the column means 4.332."""

import math

import numpy as np

from _mcp import digits_path
from mhb.figlib import WIDE, figure

X, M, MU, Y, LAMS, PATH = digits_path(0.5)


def rmse(Z, sel):
    return float(np.sqrt(((Z - Y)[sel] ** 2).mean()))


TEST = [rmse(Z, ~M) for Z in PATH]
TRAIN = [rmse(Z, M) for Z in PATH]
RANKS = [np.linalg.matrix_rank(Z, 1e-6) for Z in PATH]
MEAN = rmse(np.zeros_like(Y), ~M)
assert (RANKS[0], RANKS[2], RANKS[-1]) == (4, 16, 57)
assert [round(TEST[k], 3) for k in (0, 2, 13)] == [4.014, 3.412, 3.171]
assert round(TRAIN[-1], 3) == 0.066 and round(MEAN, 3) == 4.332
lg = math.log10

ALT = ("Two falling curves over the penalty on a log scale from 2 to 216, read from right to left. The error on "
       "the hidden entries falls from 4.0 to 3.2 and is flat for penalties below 25. The error on the observed "
       "entries falls from 3.8 to near 0. A dashed line at 4.3 marks the column means.")


@figure("c5-mcp-path", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def lam_path(c):
    xs = [lg(v) for v in LAMS]
    c.axes(0.25, 2.45, 0, 4.8, xlabel=r"\lambda", ylabel=r"\text{RMSE}", xticks=[lg(v) for v in (2, 5, 20, 50, 200)],
           xticklabels=["2", "5", "20", "50", "200"], yticks=[1, 2, 3, 4], origin=(0.25, 0), zero="", over=0.05)
    c.segment((0.25, MEAN), (2.4, MEAN), color="muted", width=0.6, dash="dashed")
    for ys, col in ((TEST, "series1"), (TRAIN, "series2")):
        c.curve(list(zip(xs, ys)), color=col, width=1.0)
        for p in zip(xs, ys):
            c.point(p, color=col, r=1.2)
    for k in (0, 2, 6, 13):
        c.label((xs[k], TEST[k]), rf"{RANKS[k]}", pos="right" if k == 0 else "above", size="scriptsize")
    c.text((xs[9], TEST[9]), "hidden", pos="below", color="series1", size="scriptsize")
    c.text((xs[9], TRAIN[9]), "observed", pos="above right", color="series2", size="scriptsize")
    c.text((2.4, MEAN), "column means", pos="above left", color="muted", size="scriptsize")
