"""A2, Chapter 6, fig:jor-exp-entries. The entries t^j e^{-t} / j! of e^{t J_4(-1)} for j = 0, 1, 2, 3.

The entry for j has its maximum at t = j, where its derivative t^{j-1} e^{-t} (j - t) / j! changes sign. The method:
the program compares the closed formula with the partial sums of the exponential series of t J_4(-1) at t = 2.5,
and checks the place of each maximum on a fine grid.
"""

import math

import numpy as np

from mhb.figlib import WIDE, figure

k = 4
J = -np.eye(k) + np.diag(np.ones(k - 1), 1)
t0 = 2.5
S, term = np.eye(k), np.eye(k)
for m in range(1, 60):
    term = term @ (t0 * J) / m
    S = S + term
for j in range(k):
    assert abs(S[0, j] - t0 ** j * math.exp(-t0) / math.factorial(j)) < 1e-12

T = np.linspace(0, 9, 9001)
for j in range(1, k):
    assert abs(T[np.argmax(T ** j * np.exp(-T))] - j) < 1e-3


def entry(j):
    return lambda t: t ** j * math.exp(-t) / math.factorial(j)


ALT = ("A graph with t from 0 to 9 across and values from 0 to 1 up. Four curves: e to the minus t starts at 1 and "
       "falls; t e to the minus t rises to about 0.37 at t equal to 1 and falls; the curves for j equal to 2 and 3 "
       "rise to their maxima at t equal to 2 and 3, each lower than the one before, and fall to 0.")


@figure("a2-jor-exp-entries", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def exp_entries(c):
    c.axes(0, 9, 0, 1.05, xlabel="t", ylabel="", xticks=[1, 2, 3, 4, 5, 6, 7, 8], yticks=[0.5, 1], grid=True)
    for j in range(k):
        col = f"series{j + 1}"
        c.function(entry(j), 0, 9, color=col)
        if j:
            c.point((j, entry(j)(j)), color=col)
        c.label((j, entry(j)(j)) if j else (0.25, entry(0)(0.25)), f"j = {j}", pos="above right", color=col,
                size="footnotesize", gap=3)
