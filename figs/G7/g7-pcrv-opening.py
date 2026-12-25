"""G7, Chapter 6, fig:pcrv-opening. The real points of six curves with a singular point at the origin.

Each curve is drawn from a parametrization, and the program checks the equation at every point that it draws. It also
checks that the partial derivatives are 0 at the origin: no equation has a term of degree 0 or 1.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

# Each equation f = 0 is a dict (i, j) -> coefficient of x^i y^j.
EQUATIONS = [
    ("y^2 = x^3 + x^2", {(0, 2): 1, (3, 0): -1, (2, 0): -1}),
    ("y^2 = x^3 - x^2", {(0, 2): 1, (3, 0): -1, (2, 0): 1}),
    ("y^2 = x^3", {(0, 2): 1, (3, 0): -1}),
    ("y^2 - y^3 = x^4", {(0, 2): 1, (0, 3): -1, (4, 0): -1}),
    ("(x^2 + y^2)^2 + 3x^2y = y^3", {(4, 0): 1, (2, 2): 2, (0, 4): 1, (2, 1): 3, (0, 3): -1}),
    ("y^3 = x^4", {(0, 3): 1, (4, 0): -1}),
]


def f(eq, x, y):
    return sum(c * x**i * y**j for (i, j), c in eq.items())


t = np.linspace(-1.6, 1.6, 121)
u = np.linspace(-0.8, 0.8, 81)
s = np.linspace(-1.2, 1.2, 81)
th = np.linspace(0, np.pi, 181)
v = 1 - np.linspace(0, 1, 61)**2                     # y from 1 to 0 on the closed part
w = -np.linspace(0, 1.3, 61)                         # y below 0
r = np.sin(th)**3 - 3 * np.cos(th)**2 * np.sin(th)   # the polar equation of the fifth curve
quart = lambda y: (y**2 * (1 - y))**0.25
CURVES = [
    [(t**2 - 1, t * (t**2 - 1))],
    [(1 + u**2, u * (1 + u**2))],
    [(s**2, s**3)],
    [(np.concatenate([quart(v), -quart(v)[::-1]]), np.concatenate([v, v[::-1]])),
     (np.concatenate([-quart(w)[::-1], quart(w)]), np.concatenate([w[::-1], w]))],
    [(r * np.cos(th), r * np.sin(th))],
    [(s**3, s**4)],
]
for (_, eq), parts in zip(EQUATIONS, CURVES):
    assert min(i + j for i, j in eq) >= 2
    assert all(np.allclose(f(eq, x, y), 0, atol=1e-9) for x, y in parts)

VIEWS = [(-1.3, 1.3, -1.15, 1.15), (-0.7, 1.9, -1.15, 1.15), (-0.8, 1.8, -1.15, 1.15),
         (-1.3, 1.3, -1.2, 1.1), (-1.3, 1.3, -1.2, 1.1), (-1.3, 1.3, -0.8, 1.5)]

ALT = ("Six curves with a marked point. First row: a curve that crosses itself in the point, a curve to the right of "
       "the isolated point, and a curve with a cusp. Second row: two branches that touch in the point, three loops "
       "that meet in it, and a curve like a wide V, slightly rounded, with its lowest point there.")


@figure("g7-pcrv-opening", size=(FULL, 3.5), panels=6, cols=3, alt=ALT)
def opening(*cs):
    for c, (name, _), parts, box in zip(cs, EQUATIONS, CURVES, VIEWS):
        c.view(*box)
        for x, y in parts:
            c.path(np.column_stack([x, y]), color="accent", width=style.CURVE)
        c.point((0, 0), color="ink")
        c.caption = f"${name}$"
