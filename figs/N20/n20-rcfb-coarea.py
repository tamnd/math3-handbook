"""N20, Chapter 4, fig:rcfb-coarea. The unit sphere with the levels of its height, and the length of the levels.

The level at the height t is a circle with the length 2 pi sqrt(1 - t^2). The program checks that the area under this curve is
pi^2, and that the integral of sqrt(1 - x3^2) over the sphere has the same value.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, tint

n = 200000
t = -1 + 2 * (np.arange(n) + 0.5) / n
assert math.isclose(np.sum(2 * math.pi * np.sqrt(1 - t * t)) * 2 / n, math.pi ** 2, rel_tol=1e-6)
u = math.pi * (np.arange(n) + 0.5) / n
assert math.isclose(np.sum(np.sin(u) * 2 * math.pi * np.sin(u)) * math.pi / n, math.pi ** 2, rel_tol=1e-9)
AZ, EL = -60.0, 18.0
EYE = np.array([math.cos(math.radians(EL)) * math.cos(math.radians(AZ)),
                math.cos(math.radians(EL)) * math.sin(math.radians(AZ)), math.sin(math.radians(EL))])
HEIGHTS = (-0.8, -0.5, -0.2, 0.1, 0.4, 0.7, 0.9)


def level(h):
    """The front and the back part of the circle at the height h, each as one list of points."""
    r = math.sqrt(1 - h * h)
    a = np.radians(AZ + np.linspace(0, 360, 361))
    p = np.stack([r * np.cos(a), r * np.sin(a), np.full_like(a, h)], axis=1)
    front = p @ EYE >= 0
    if front.all():
        return p, None
    k = int(np.argmin(front))          # the first point at the back, going from the point next to the eye
    p, front = np.roll(p[:-1], 180, axis=0), np.roll(front[:-1], 180)
    assert 0 < k < 181
    return p[front], np.concatenate([p[180 + k - 1:], p[:180 - k + 2]])


ALT = ("Two panels. (a) A sphere with seven horizontal circles at different heights. The back half of each circle is dashed. "
       "(b) The length of the circle at the height t, as a function of t from -1 to 1. The curve is a half ellipse with the "
       "height 2 pi, and the region under it is shaded.")


@figure("n20-rcfb-coarea", size=(FULL * 0.9, 2.2), panels=2, share=False, ratios=(1, 1.3), view=(AZ, EL), aspect="auto",
        alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.circle((0, 0), 1, color="ink", width=0.9)
    for h in HEIGHTS:
        front, back = level(h)
        one.path(front[::4] if len(front) % 4 == 1 else np.concatenate([front[::4], front[-1:]]), color="accent", width=1.0)
        if back is not None:
            one.path(back[::4], color="accent", width=0.5, dash="dashed")
    s = np.linspace(-math.pi / 2, math.pi / 2, 121)
    pts = [(math.sin(a), 2 * math.pi * math.cos(a)) for a in s]
    two.path(pts, color=None, closed=True, fill=tint("accent", 0.85), layer=1)
    two.axes(-1, 1, 0, 7, xlabel="t", ylabel="", xticks=[-1, 1], yticks=[2 * math.pi], yticklabels=[r"2\pi"], over=0.15)
    two.path(pts, color="accent", width=1.3)
    two.label((0.42, 2.6), r"\pi^2", pos="center")
