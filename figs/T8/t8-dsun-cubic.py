"""T8, Chapter 10, fig:dsun-cubic. The curve x^3 + x^2 y - 2 x y^2 - y^3 = 1, its nine lattice points and its asymptotes.

The program searches the square |x|, |y| <= 400 with integers and checks the three roots of t^3 + t^2 - 2t - 1.
"""

import math

from mhb.figlib import figure


def form(x, y):
    return x**3 + x * x * y - 2 * x * y * y - y**3


NINE = [(x, y) for x in range(-400, 401) for y in range(-400, 401) if form(x, y) == 1]
assert sorted(NINE) == sorted([(1, 0), (0, -1), (-1, 1), (-1, -1), (2, -1), (-1, 2), (5, 4), (4, -9), (-9, 5)])
ROOTS = [2 * math.cos(2 * math.pi * k / 7) for k in (1, 2, 3)]
assert [f"{t:.4f}" for t in ROOTS] == ["1.2470", "-0.4450", "-1.8019"]
assert all(abs(form(t, 1)) < 1e-12 for t in ROOTS)
B = 10.0


def branches():
    """The three branches: in the direction phi the curve has the radius form(cos phi, sin phi)^(-1/3)."""
    cuts = sorted((math.atan2(s, s * t)) % (2 * math.pi) for t in ROOTS for s in (1, -1))
    cuts.append(cuts[0] + 2 * math.pi)
    for a, b in zip(cuts, cuts[1:]):
        m = (a + b) / 2
        if form(math.cos(m), math.sin(m)) <= 0:
            continue
        pts = []
        for k in range(1, 4000):
            phi = a + (b - a) * (1 - math.cos(math.pi * k / 4000)) / 2
            r = form(math.cos(phi), math.sin(phi)) ** (-1 / 3)
            p = (r * math.cos(phi), r * math.sin(phi))
            if max(abs(p[0]), abs(p[1])) <= B and (not pts or math.dist(p, pts[-1]) > 0.08):
                pts.append(p)
        yield pts


ALT = ("A curve with three branches in the square with |x| and |y| up to 10. Each branch bends between two of three dashed lines "
       "through 0 and comes close to them. The nine lattice points (1, 0), (0, -1), (-1, 1), (-1, -1), (2, -1), (-1, 2), (5, 4), "
       "(4, -9) and (-9, 5) are marked.")
NAMED = {(5, 4): ("(5, 4)", "below right"), (4, -9): ("(4, -9)", "left"), (-9, 5): ("(-9, 5)", "above right")}


@figure("t8-dsun-cubic", size=(3.9, 3.6), aspect="equal", alt=ALT)
def plot(c):
    c.view(-11.4, 12.2, -11, 11)
    c.axes(-B, B, -B, B, xticks=[-5, 5], yticks=[-5, 5], zero="", over=0.6)
    for k, t in enumerate(ROOTS):
        s = B / max(1, abs(t))
        c.path([(-s * t, -s), (s * t, s)], color="muted", width=0.6, dash="dashed")
    for pts in branches():
        c.path(pts, color="series1", width=1.1)
    for p in NINE:
        c.point(p, color="series2", r=2.0)
    for p, (name, pos) in NAMED.items():
        c.label(p, name, pos=pos, size="footnotesize", halo=True)
    c.label((10, 5.7), r"x = \theta_1y", pos="center", size="footnotesize")
    c.label((-B * ROOTS[1], -B), r"x = \theta_2y", pos="below right", size="footnotesize", gap=1)
    c.label((10.2, -3.8), r"x = \theta_3y", pos="center", size="footnotesize")
