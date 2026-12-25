"""N20, Chapter 12, fig:scon-opening. The diagonal and the curves of minimal hypersurfaces in the quarter plane for k = 1, 2, 3.

The curves solve theta' = k (cos theta / v - sin theta / u) from the point (1, 0) of the axis at a right angle, by the method of Runge
and Kutta. They are scaled so that the first point on the diagonal is (1, 1). The program checks the costs of the curves against the
diagonal, the ends 0.636 and 0.314, and that the curve for k = 3 stays below the diagonal.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint


def profile(k, limit, h=2e-3):
    def f(y):
        return np.array([math.cos(y[2]), math.sin(y[2]), k * (math.cos(y[2]) / y[1] - math.sin(y[2]) / y[0]), (y[0] * y[1]) ** k])

    e = h / 10
    y, s, out = np.array([1 + k * e * e / (2 * k + 2), e, math.pi / 2 - k * e / (k + 1), e ** (k + 1) / (k + 1)]), e, []
    while s < limit and y[1] < y[0]:
        out.append(y)
        d = h * max(min(1, 20 * y[1]), min(s, 3))
        a = f(y)
        b = f(y + d / 2 * a)
        c = f(y + d / 2 * b)
        y, s = y + d / 6 * (a + 2 * b + 2 * c + f(y + d * c)), s + d
    if y[1] < y[0]:
        return np.array(out), None
    p, q = out[-1], y
    t = (p[0] - p[1]) / ((p[0] - p[1]) - (q[0] - q[1]))
    z = p + t * (q - p)
    return np.array([*out, z]), z


DATA = {}
for k, cost, end in ((1, 0.46268, 0.636), (2, 0.28281, 0.314)):
    pts, z = profile(k, 100)
    b = z[0]
    assert abs(z[3] / b ** (2 * k + 1) - cost) < 1e-5 and abs(1 / b - end) < 5e-4
    assert cost < math.sqrt(2) / (2 * k + 1)
    DATA[k] = np.vstack([[1 / b, 0], pts[:, :2] / b])
pts, z = profile(3, 200)
assert z is None and (pts[:, 1] < pts[:, 0]).all()
pts = pts[:, :2] * 0.6
DATA[3] = np.vstack([[0.6, 0], pts[(pts[:, 0] < 1.15)]])
ALT = ("Three quarter planes, each with a straight diagonal from the origin. In (a) a curve starts at the point (0.64, 0) of the "
       "horizontal axis, at a right angle, and ends at (1, 1) on the diagonal. In (b) such a curve starts at (0.31, 0), comes near "
       "to the diagonal early and ends at (1, 1). In (c) a curve starts at (0.6, 0), bends toward the diagonal and stays below it.")


@figure("n20-scon-opening", size=(FULL * 0.95, 2.05), panels=3, share=True, alt=ALT)
def draw(a, b, c):
    words = {1: r"$k = 1$: $0.4627 < 0.4714$", 2: r"$k = 2$: $0.28281 < 0.28284$", 3: r"$k = 3$: diagonal $0.2020$"}
    for panel, k in ((a, 1), (b, 2), (c, 3)):
        panel.axes(0, 1.15, 0, 1.15, xlabel="u", ylabel="v", xticks=(1,), yticks=(1,), over=0.1)
        curve = DATA[k][::max(1, len(DATA[k]) // 150)]
        curve = np.vstack([curve, DATA[k][-1:]])
        far = 1.15 if k == 3 else 1
        panel.region([(0, 0), *curve, (far, far)] if k < 3 else [(0, 0), *curve, (1.15, 1.15)], color="accent", k=0.9)
        panel.segment((0, 0), (far, far), color="ink", width=1.1)
        panel.path(curve, color="accent", width=1.4)
        if k < 3:
            panel.point((1, 1))
        panel.caption = words[k]
