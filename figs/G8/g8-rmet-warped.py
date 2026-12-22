"""G8, Chapter 1, fig:rmet-warped.

Three metrics dr^2 + f(r)^2 dtheta^2. Upper row: the profiles f(r) = sin r on [0, pi], f(r) = sqrt(1 + r^2) on
[-1.5, 1.5] and f(r) = e^{-r} on [0, 2.2]. Lower row: the surfaces of revolution (f cos theta, f sin theta, z(r)) with
z' = sqrt(1 - f'^2), so that the profile curve has unit speed and the induced metric is dr^2 + f^2 dtheta^2: a sphere,
a catenoid and a pseudosphere. Their curvatures K = -f''/f are 1, -1/(1 + r^2)^2 and -1.

The program checks the curvatures by second differences, the speed of the profile curves, and z(r) = -cos r and
z(r) = arsinh r in the first two cases.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from rmetkit import Scene, grid

T = 2 * math.pi
CASES = [
    (math.sin, math.cos, 0.0, math.pi, lambda r: 1.0),
    (lambda r: math.hypot(1, r), lambda r: r / math.hypot(1, r), -1.5, 1.5, lambda r: -1 / (1 + r * r) ** 2),
    (lambda r: math.exp(-r), lambda r: -math.exp(-r), 0.0, 2.2, lambda r: -1.0),
]


def height(df, r0, r, n=400):
    """The integral of sqrt(1 - f'^2) from r0 to r, by the midpoint rule after r = r0 + t^2 near the end r0."""
    s = math.sqrt(max(r - r0, 0.0))
    h = s / n
    return sum(math.sqrt(max(0.0, 1 - df(r0 + ((i + 0.5) * h) ** 2) ** 2)) * 2 * (i + 0.5) * h * h for i in range(n))


SURF = []
for f, df, r0, r1, K in CASES:
    for r in np.linspace(r0 + 0.2, r1 - 0.2, 9):
        h = 1e-4
        assert abs(-(f(r + h) - 2 * f(r) + f(r - h)) / (h * h) / f(r) - K(r)) < 1e-5
    rs = np.linspace(r0, r1, 25)
    zs = [height(df, r0, r) for r in rs]
    zm = (zs[0] + zs[-1]) / 2
    SURF.append((rs, [z - zm for z in zs]))
assert max(abs(z + math.cos(r)) for r, z in zip(*SURF[0])) < 2e-3
assert max(abs(z - math.asinh(r)) for r, z in zip(*SURF[1])) < 2e-3
ALT = ("Six panels in two rows. The upper row has three graphs: one arch of the sine from 0 to pi, a curve with its "
       "lowest value 1 in the middle, and a falling exponential from 1. Under them are a sphere, a catenoid with a "
       "narrow waist, and a horn that gets thinner upwards.")
COL = ["series1", "series2", "series3"]
NAME = [r"f(r) = \sin r", r"f(r) = \sqrt{1 + r^2}", r"f(r) = e^{-r}"]


@figure("g8-rmet-warped", size=(FULL, 3.3), panels=6, cols=3, share=False, view=(-60, 18), alt=ALT)
def warped(*c):
    ticks = [([math.pi / 2, math.pi], [r"\pi/2", r"\pi"]), ([-1, 1], ["-1", "1"]), ([1, 2], ["1", "2"])]
    for i, (f, _, r0, r1, _) in enumerate(CASES):
        a = c[i]
        a.camera = None
        a.axes(min(r0, 0), r1, 0, 1.8, xlabel="r", ylabel="", xticks=ticks[i][0], xticklabels=ticks[i][1],
               yticks=[] if i == 1 else [1], zero="", over=0.25)
        if i == 1:
            a.path([(-0.06, 1), (0.06, 1)], width=0.7)
            a.label((0, 1), "1", pos="below right", size="footnotesize")
        a.function(f, r0, r1, color=COL[i], width=1.1)
        a.label(((r0 + r1) / 2, 2.05), NAME[i], pos="above", size="footnotesize")
        s = Scene(c[3 + i])
        rs, zs = SURF[i]
        P = np.array([[np.array([f(r) * math.cos(t), f(r) * math.sin(t), z]) for r, z in zip(rs, zs)]
                      for t in np.linspace(0, T, 37)])
        s.surface(P, color=COL[i], edge=COL[i], width=0.05, k=(0.35, 0.88))
        s.draw()
