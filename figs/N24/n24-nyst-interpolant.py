"""N24, Chapter 12, fig:nyst-interpolant. Three numbers and the function u_2 through them.

The equation is u(x) - (1/2) int_0^1 e^(xy) u(y) dy = g with the solution e^x, and the rule is the trapezoid rule with 2
steps. The program solves the system for z_0, z_1, z_2 and checks the values u_2(0) and u_2(1) and the largest error.
"""

import numpy as np

from mhb.figlib import FULL, figure

X, W = np.array([0, 0.5, 1]), np.array([0.25, 0.5, 0.25])


def g(x):
    return np.exp(x) - (np.exp(x + 1) - 1) / (2 * (x + 1))


Z = np.linalg.solve(np.eye(3) - 0.5 * np.exp(np.outer(X, X)) * W, g(X))


def u2(x):
    return float(g(x) + 0.5 * np.exp(x * X) @ (W * Z))


assert abs(u2(0) - 1.131517) < 1e-6 and abs(u2(1) - 3.073493) < 1e-6
assert all(abs(u2(x) - z) < 1e-12 for x, z in zip(X, Z))
assert abs(max(abs(u2(x) - np.exp(x)) for x in np.linspace(0, 1, 201)) - 0.355) < 1e-3
assert all(u2(x) > np.exp(x) for x in np.linspace(0, 1, 201))

ALT = ("Two rising curves for x from 0 to 1. The solid curve goes through three dots at x = 0, one half and 1, with the "
       "heights 1.13, 1.86 and 3.07. The dashed curve of the exponential function lies below it, from 1 at x = 0 to 2.72 "
       "at x = 1.")
assert abs(Z[0] - 1.13) < 0.005 and abs(Z[1] - 1.86) < 0.005 and abs(Z[2] - 3.07) < 0.005


@figure("n24-nyst-interpolant", size=(FULL * 0.62, 2.5), aspect="auto", alt=ALT)
def interpolant(c):
    c.axes(0, 1.0, 0, 3.2, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=[r"\frac12", "1"], yticks=[1, 2, 3],
           over=0.08)
    c.function(lambda x: float(np.exp(x)), 0, 1, n=80, color="series2", width=1.1, dash="dashed")
    c.function(u2, 0, 1, n=80, color="series1", width=1.3)
    c.points(list(zip(X, Z)), color="ink", r=2.0)
    c.label((0.72, u2(0.72)), "u_2", pos="above left", size="footnotesize", color="series1", gap=4)
    c.label((0.8, float(np.exp(0.8))), "e^x", pos="below right", size="footnotesize", color="series2", gap=4)
    c.label((0, Z[0]), "z_0", pos="above right", size="footnotesize", gap=5)
    c.label((0.5, Z[1]), "z_1", pos="above left", size="footnotesize", gap=4)
    c.label((1, Z[2]), "z_2", pos="above left", size="footnotesize", gap=4)
