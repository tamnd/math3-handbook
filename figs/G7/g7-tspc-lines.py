"""G7, Chapter 5, fig:tspc-lines. Orders of contact of lines through the origin with a parabola, a node and a cusp.

The program computes the order of the zero of f(ta, tb) at t = 0 for each line that it draws.
"""

import numpy as np

from mhb.figlib import WIDE, figure, style

# Each f is a dict (i, j) -> coefficient of x^i y^j.
PARABOLA = {(0, 1): 1, (2, 0): -1}
NODE = {(0, 2): 1, (2, 0): -1, (3, 0): -1}
CUSP = {(0, 2): 1, (3, 0): -1}


def order(f, a, b):
    parts = {}
    for (i, j), c in f.items():
        parts[i + j] = parts.get(i + j, 0) + c * a**i * b**j
    return min(d for d, c in parts.items() if c != 0)


GENERAL = [(2, 1), (1, 3), (-1, 2), (0, 1)]
CASES = [(PARABOLA, 1, [(1, 0)], 2), (NODE, 2, [(1, 1), (1, -1)], 3), (CUSP, 2, [(1, 0)], 3)]
for f, m, special, top in CASES:
    assert all(order(f, a, b) == m for a, b in GENERAL) and all(order(f, a, b) == top for a, b in special)

R = 1.3
x = np.linspace(-1.2, 1.2, 61)
t = np.linspace(-1.55, 1.55, 101)
s = np.linspace(-1.12, 1.12, 81)
CURVES = [np.column_stack([x, x * x]), np.column_stack([t * t - 1, t * (t * t - 1)]), np.column_stack([s * s, s**3])]
assert np.allclose(CURVES[1][:, 1]**2, CURVES[1][:, 0]**2 * (CURVES[1][:, 0] + 1))
NAMES = ["y = x^2", "y^2 = x^2(x + 1)", "y^2 = x^3"]

ALT = ("Three curves through the origin: a parabola, a curve that crosses itself, and a curve with a cusp. Four thin lines go "
       "through the origin in each. Dashed are the horizontal line for the parabola and the cusp, and the two diagonals for "
       "the curve that crosses itself.")


@figure("g7-tspc-lines", size=(WIDE * 0.95, 1.95), panels=3, alt=ALT)
def lines(*cs):
    for c, pts, name, (_, _, special, _) in zip(cs, CURVES, NAMES, CASES):
        c.view(-R, R, -R, R)
        for a, b in GENERAL:
            c.line((0, 0), (a, b), color="muted", width=style.CONSTR)
        for a, b in special:
            c.line((0, 0), (a, b), color="ink", width=1.0, dash="dashed")
        c.path(pts, color="accent", width=style.CURVE)
        c.point((0, 0), color="ink")
        c.caption = f"${name}$"
