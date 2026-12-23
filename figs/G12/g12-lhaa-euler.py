"""G12, Chapter 5, fig:lhaa-euler.

(a) The density (1/2) sin(beta) of the Euler angle beta for Haar measure of SO(3), cut into six strips of equal
probability. (b) The unit sphere with the circles at the same angles from the axis.

The program checks that cos(beta) goes down by 1/3 at each cut, that each strip has the probability 1/6, and that the
last column of R_z(alpha) R_y(beta) has the angle beta to e3.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

CUTS = [math.acos(1 - k / 3) for k in range(7)]


def simpson(f, a, b, n=200):
    x = np.linspace(a, b, n + 1)
    y = f(x)
    return (b - a) / (3 * n) * (y[0] + y[-1] + 4 * y[1:-1:2].sum() + 2 * y[2:-1:2].sum())


for u, v in zip(CUTS, CUTS[1:]):
    assert math.isclose(simpson(lambda t: np.sin(t) / 2, u, v), 1 / 6, abs_tol=1e-9)
    assert math.isclose(math.cos(u) - math.cos(v), 1 / 3, abs_tol=1e-12)
for al in (0.3, 2.0):
    for be in CUTS:
        z = np.array([[math.cos(al), -math.sin(al), 0], [math.sin(al), math.cos(al), 0], [0, 0, 1]])
        y = np.array([[math.cos(be), 0, math.sin(be)], [0, 1, 0], [-math.sin(be), 0, math.cos(be)]])
        assert math.isclose((z @ y @ [0, 0, 1])[2], math.cos(be), abs_tol=1e-12)
ALT = ("On the left an arch over the interval from 0 to pi, cut into six strips. The two outer strips are wide and low. On "
       "the right a sphere, cut by five horizontal circles at equal distances in height.")
X, Y = 4.4 / math.pi, 4.2
EL = math.radians(16)


def seen(t, h):
    """The point of the sphere at the height h and the longitude t, seen from the elevation EL (right, up, depth)."""
    r = math.sqrt(max(0.0, 1 - h * h))
    x, y = r * math.sin(t), r * math.cos(t)
    return x, h * math.cos(EL) - y * math.sin(EL), y * math.cos(EL) + h * math.sin(EL)


@figure("g12-lhaa-euler", size=(FULL, 2.35), panels=2, share=False, ratios=(1.45, 1.0), alt=ALT)
def picture(l, r):
    for i, (u, v) in enumerate(zip(CUTS, CUTS[1:])):
        top = [(X * t, Y * math.sin(t) / 2) for t in np.linspace(u, v, 40)]
        l.region([(X * u, 0), *top, (X * v, 0)], k=0.72 if i % 2 == 0 else 0.9)
    for u in CUTS[1:-1]:
        l.path([(X * u, 0), (X * u, Y * math.sin(u) / 2)], color="accent", width=0.6)
    l.curve([(X * t, Y * math.sin(t) / 2) for t in np.linspace(0, math.pi, 160)])
    l.axes(0, X * math.pi, 0, Y / 2, xlabel=r"\beta", ylabel="", xticks=[X * math.pi / 2, X * math.pi],
           xticklabels=[r"\frac{\pi}{2}", r"\pi"], yticks=[Y / 2], yticklabels=[r"\frac12"], over=0.4)
    l.label((X * 2.45, Y * math.sin(2.45) / 2), r"\frac12\sin\beta", pos="above right", gap=3, box=(1.0, 0.5),
            color="accent")
    r.circle((0, 0), 1, color="ink", width=1.0)
    for be in CUTS[1:-1]:
        h = math.cos(be)
        pts = [seen(t, h) for t in np.linspace(0, 2 * math.pi, 241)]
        front = [p[2] >= 0 for p in pts]
        run, state = [], None
        for p, f in zip(pts, front):
            if f != state and run:
                r.path([*run, p[:2]], color="accent" if state else "muted", width=1.0 if state else 0.5,
                       dash="solid" if state else "dashed", layer=2 if state else 1)
                run = []
            state = f
            run.append(p[:2])
        if len(run) > 1:
            r.path(run, color="accent" if state else "muted", width=1.0 if state else 0.5,
                   dash="solid" if state else "dashed", layer=2 if state else 1)
    pole = (0.0, math.cos(EL))
    r.arrow(pole, (0, 1.42), color="ink", width=0.8)
    r.label((0, 1.42), r"\mathbf{e}_3", pos="right", gap=3)
    r.point(pole, r=1.5)
    l.caption, r.caption = "", ""
