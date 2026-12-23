"""G13, Chapter 9, fig:lbd-divisor. The zeros, the poles and the signs of f = (XY - 1)/(X + Y)^3 in the real plane."""

from mhb.figlib import FULL, figure

R, N = 3.0, 90
f = lambda x, y: (x * y - 1) / (x + y) ** 3
SIGNS = {(2.0, 2.0): 1, (1.55, -0.6): -1, (-1.55, 0.6): 1, (-2.0, -2.0): -1}
assert all((f(*p) > 0) == (s > 0) for p, s in SIGNS.items())
# the orders: f changes its sign at a general point of the hyperbola and of the line, and the three orders have the degree 0
assert f(2, 0.5 + 1e-3) > 0 > f(2, 0.5 - 1e-3) and f(1, -1 + 1e-3) < 0 < f(1, -1 - 1e-3)
assert 2 * 1 + 1 * (-3) + 1 * 1 == 0
BRANCH = [(R ** (2 * i / N - 1), R ** (1 - 2 * i / N)) for i in range(N + 1)]
assert all(abs(x * y - 1) < 1e-9 for x, y in BRANCH)
OTHER = [(-x, -y) for x, y in BRANCH]

ALT = ("A square of the plane with a hyperbola in two branches and the line x + y = 0 through the origin. The function is positive above "
       "the upper branch and between the line and the lower branch, where the picture is shaded, and negative in the other two parts. "
       "The hyperbola has the order 1 and the line the order -3.")


@figure("g13-lbd-divisor", size=(FULL, 2.9), alt=ALT)
def divisor(c):
    c.region(BRANCH + [(R, R)], color="accent", k=0.85)
    c.region([(-R, R), (R, -R)] + OTHER, color="accent", k=0.85)
    c.polygon([(-R, -R), (R, -R), (R, R), (-R, R)], color="muted", width=0.5)
    for branch in (BRANCH, OTHER):
        c.curve(branch, color="accent", width=1.5)
    c.segment((-R, R), (R, -R), color="ink", width=1.5)
    for p, s in SIGNS.items():
        c.label(p, "+" if s > 0 else "-", pos="center")
    c.label((R, 1 / R), "xy = z^2", pos="right", size="small", gap=6, color="accent")
    c.text((R, 1 / R - 0.62), "order 1", pos="right", size="small", gap=6, color="accent")
    c.label((R, -R + 0.62), "x + y = 0", pos="right", size="small", gap=6)
    c.text((R, -R), "order $-3$", pos="right", size="small", gap=6)
