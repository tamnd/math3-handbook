"""C24, Chapter 4, fig:stbz-static. Closed orbits of x'' = g(x) (Section 4.6).

For a continuous g with g(0) = 0 the energy E = v^2 / 2 - G(x), with G(x) the integral of g from 0 to x and v = x',
is constant along each solution. Panel (a): the static law g(x) = -x. Panel (b): g(x) = -x^3. Each panel shows the
orbits through (0, v0) for v0 = 0.3, 1.5 and 2, drawn as the level sets E = v0^2 / 2, with an arrow for the sense of
motion. The program checks with Runge-Kutta steps that a solution of panel (b) stays on its level set and comes
back to its start, and that the arrows point along the field.
"""

import numpy as np

from mhb.figlib import FULL, figure

V0S = (0.3, 1.5, 2.0)
LAWS = {"a": (lambda x: -x, lambda x: -x ** 2 / 2), "b": (lambda x: -x ** 3, lambda x: -x ** 4 / 4)}


def level(g_int, v0, n=400):
    """The closed curve v^2 / 2 - G(x) = v0^2 / 2, as a list of points, for G(x) = g_int(x) <= 0."""
    e = v0 ** 2 / 2
    # x_max solves -G(x) = e; find it by bisection on [0, 10]
    lo, hi = 0.0, 10.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if -g_int(mid) < e else (lo, mid)
    xm = lo
    th = np.linspace(0, np.pi, n)
    xs = xm * np.cos(th)
    top = np.sqrt(np.maximum(2 * (e + g_int(xs)), 0.0))
    upper = np.column_stack([xs[::-1], top[::-1]])
    lower = np.column_stack([xs, -top])
    return np.vstack([upper, lower, upper[:1]]), xm


CURVES = {k: [level(gi, v0) for v0 in V0S] for k, (_, gi) in LAWS.items()}

# panel (b): integrate x' = v, v' = -x^3 from (0, 1) and check E = 1/2 and the return to the start
g, gi = LAWS["b"]


def field(y):
    return np.array([y[1], g(y[0])])


y, h, ts, back = np.array([0.0, 1.0]), 1e-3, 0.0, None
path = [y]
for i in range(20000):
    k1 = field(y)
    k2 = field(y + h / 2 * k1)
    k3 = field(y + h / 2 * k2)
    k4 = field(y + h * k3)
    y = y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    path.append(y)
    assert abs(y[1] ** 2 / 2 + y[0] ** 4 / 4 - 0.5) < 1e-9
    if back is None and i > 100 and path[-2][0] < 0 <= y[0] and y[1] > 0:
        back = i
assert back is not None and abs(path[back + 1][1] - 1) < 1e-3


def arrow_at(g, pts, h=0.13):
    """A short arrow on the curve, at the point of the first quadrant nearest to the line v = x."""
    q = pts[(pts[:, 0] > 0) & (pts[:, 1] > 0)]
    p = q[np.argmin(np.abs(q[:, 0] - q[:, 1]))]
    d = np.array([p[1], g(p[0])])
    d = d / np.linalg.norm(d)
    assert d[0] > 0 and d[1] < 0  # in the first quadrant the motion goes right and down
    return p - h * d, p + h * d


ALT = ("Two phase planes with x across and x' up. Left, for the law g(x) = -x: three circles about the origin, of "
       "radius 0.3, 1.5 and 2, run through clockwise. Right, for g(x) = -x^3: three closed curves about the origin "
       "that are flat at the top and the bottom, through the points (0, 0.3), (0, 1.5) and (0, 2), also run through "
       "clockwise. The origin is a hollow dot. No curve goes to the origin.")


@figure("c24-stbz-static", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def static(left, right):
    for ax, key in ((left, "a"), (right, "b")):
        ax.view(-2.75, 2.75, -2.5, 2.75)
        ax.axes(-2.35, 2.35, -2.35, 2.35, xlabel="x", ylabel="x'", xticks=[-1, 1], yticks=[-1, 1], origin=(0, 0),
                zero="", over=0.2)
        gk = LAWS[key][0]
        for j, (pts, _) in enumerate(CURVES[key]):
            ax.curve(pts, color="accent" if j == 1 else "ink", width=0.8)
            p, q = arrow_at(gk, pts, 0.08 if j == 0 else 0.13)
            ax.arrow(p, q, color="accent" if j == 1 else "ink")
        ax.point((0, 0), hollow=True)
