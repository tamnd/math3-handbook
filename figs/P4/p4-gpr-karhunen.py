"""P4, Chapter 9, fig:gpr-karhunen. The expansion of Brownian motion on [0, 1], numpy seed 5.

Panel (a) draws e_k(t) = sqrt(2) sin((k - 1/2) pi t) for k = 1, ..., 4. Panel (b) draws one path with 50 terms and
the sum of its first 4 terms. The program checks that the e_k are orthonormal and the shares of the variance that the
text quotes: 81, 95 and 99.6 percent for 1, 4 and 50 terms.
"""

import math

import numpy as np

from _gpr import pts
from mhb.figlib import FULL, figure

N = 500
T = np.linspace(0, 1, N + 1)
K = np.arange(1, 51)
E = math.sqrt(2) * np.sin(np.outer(K - 0.5, math.pi * T))
LAM = 1 / ((K - 0.5) * math.pi) ** 2
G = (E[:4] @ E[:4].T - (E[:4, :1] @ E[:4, :1].T + E[:4, -1:] @ E[:4, -1:].T) / 2) / N
assert np.abs(G - np.eye(4)).max() < 1e-9
assert [f"{100 * LAM[:n].sum() / 0.5:.{d}f}" for n, d in ((1, 0), (4, 0), (50, 1))] == ["81", "95", "99.6"]
Z = np.random.default_rng(5).standard_normal(50)
TERMS = (np.sqrt(LAM) * Z)[:, None] * E
FOUR, FIFTY = TERMS[:4].sum(axis=0), TERMS.sum(axis=0)
LOW, TOP = float(min(FIFTY.min(), 0)), float(max(FIFTY.max(), 0))

if __name__ == "__main__":
    print("range", LOW, TOP, "end", FIFTY[-1])

ALT = ("(a) Four sine curves that start at 0 and reach 1.41 or -1.41 at 1, with 1, 3, 5 and 7 quarters of a wave. "
       "(b) A path with many small waves and a smooth curve that follows its large shape.")


@figure("p4-gpr-karhunen", size=(FULL, 2.2), panels=2, share=False, aspect="auto", alt=ALT)
def karhunen(a, b):
    a.axes(0, 1.04, -1.6, 1.6, xlabel="t", ylabel="", xticks=[0.5, 1], yticks=[-1, 1], over=0.05, halo=True)
    for k, dash in enumerate(("solid", "dashed", "dotted", "solid")):
        a.curve(pts(T[::4], E[k][::4]), color=f"series{k + 1}", width=1.0, dash=dash)
    lo, hi = math.floor(LOW * 2) / 2, math.ceil(TOP * 2) / 2
    b.axes(0, 1.04, lo, hi, xlabel="t", ylabel="X_t", xticks=[0.5, 1],
           yticks=[v / 2 for v in range(int(2 * lo), int(2 * hi) + 1) if v], over=0.05, halo=True)
    b.curve(pts(T, FIFTY), color="series1", width=0.6)
    b.curve(pts(T[::5], FOUR[::5]), color="series2", width=1.2)
    a.caption, b.caption = "the functions $e_1, \\ldots, e_4$", "$50$ terms and $4$ terms"
