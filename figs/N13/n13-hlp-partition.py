"""N13, Chapter 5, fig:hlp-partition. The symbols of the pieces on a logarithmic scale.

With eta(s) = exp(-1/s) for s > 0, the function Phi is 1 for |xi| <= 1 and 0 for |xi| >= 2, and
psi(xi) = Phi(xi) - Phi(2 xi). The program checks that the symbol Phi(2 xi) of the low part and the symbols psi(2^-j xi) for
0 <= j <= 4 have the sum 1 for xi <= 16, and that at most two of them are not 0 at each point.
"""

import numpy as np

from mhb.figlib import FULL, figure


def eta(s):
    return np.where(s > 0, np.exp(-1 / np.where(s > 0, s, 1)), 0.0)


def phi(x):
    x = np.abs(x)
    return eta(2 - x) / (eta(2 - x) + eta(x - 1))


def psi(x):
    return phi(x) - phi(2 * x)


T = np.linspace(-2, 5, 1401)
XI = 2.0 ** T
ROWS = np.array([phi(2 * XI)] + [psi(XI / 2 ** j) for j in range(5)])
assert np.allclose(ROWS[:, T <= 4].sum(axis=0), 1, atol=1e-12)
assert np.all((ROWS > 0).sum(axis=0) <= 2) and np.all(ROWS >= 0)
assert all(abs(psi(np.array([1.0]))[0] - 1) < 1e-12 for _ in (0,))

ALT = ("Five equal bumps of the height 1 side by side over a logarithmic axis from 1/4 to 32, with the peaks at 1, 2, 4, 8 "
       "and 16. Each bump overlaps only its neighbours. A dashed curve is 1 on the left and falls to 0 between 1/2 and 1.")


@figure("n13-hlp-partition", size=(FULL * 0.95, 1.9), aspect="auto", alt=ALT)
def partition(c):
    c.axes(-2, 5, 0, 1, xlabel=r"|\xi|", ylabel="", xticks=list(range(-2, 6)),
           xticklabels=[r"\frac14", r"\frac12", "1", "2", "4", "8", "16", "32"], yticks=[1], origin=(-2, 0), zero="", over=0.15)
    keep = ROWS[0] > 0
    c.path(list(zip(T[keep].tolist(), ROWS[0][keep].tolist())), color="muted", width=1.1, dash="dashed")
    c.label((-1.5, 1), r"\Delta_{<0}", pos="above", size="scriptsize", gap=3)
    for j in range(5):
        keep = (T >= j - 1) & (T <= j + 1)
        c.path(list(zip(T[keep].tolist(), ROWS[j + 1][keep].tolist())), color="accent" if j % 2 == 0 else "ink", width=1.2)
        c.label((j, 1), f"j = {j}", pos="above", size="scriptsize", gap=3)
