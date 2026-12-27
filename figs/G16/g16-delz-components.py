"""G16, Chapter 7, fig:delz-components. A ring, and a band that is wound around the origin more than once.

The band is the image of the points (angle w, height h) with 0 < w < END and |h| < H under
(w, h) -> (R0 + TURN w/(2 pi) + h) (cos w, sin w). This map is a local diffeomorphism, since the radius is positive.
The program asserts that the marked point has two preimages and that a point of the ring has one.
"""

import math

import numpy as np

from mhb.figlib import figure, style, tint

R0, TURN, H = 0.95, 0.24, 0.26
END = 2 * math.pi + 2.2
core = lambda w: R0 + TURN * w / (2 * math.pi)
assert core(0) - H > 0
at = lambda r, w: np.stack([r * np.cos(w), r * np.sin(w)], axis=-1)


def preimages(p):
    """The number of the angles w in (0, END) for which the band passes over p."""
    r, w = math.hypot(*p), math.atan2(p[1], p[0]) % (2 * math.pi)
    return sum(1 for k in range(3) if w + 2 * math.pi * k < END and abs(r - core(w + 2 * math.pi * k)) < H)


W0 = 1.1
MARK = at((core(W0) + core(W0 + 2 * math.pi)) / 2, W0)
assert preimages(MARK) == 2 and preimages(at(core(4.0), 4.0)) == 1 and preimages((0.0, 0.0)) == 0

ALT = ("Two panels. On the left a shaded ring with dashed edges around a small black dot. On the right a shaded band "
       "with dashed edges that goes more than once around a small black dot. In the upper right part it lies over "
       "itself, and this part is darker and has an orange dot in it.")


@figure("g16-delz-components", size=(4.9, 2.6), panels=2, alt=ALT)
def draw(a, b):
    w = np.linspace(0, 2 * math.pi, 181)
    a.region(at(1.35, w), color="series1", k=0.8)
    a.region(at(0.7, w), color="white", k=0)
    for r in (0.7, 1.35):
        a.circle((0, 0), r, color="series1", width=style.VECTOR, dash="dashed")

    def strip(lo, hi, s, t, n=181):
        v = np.linspace(s, t, n)
        return np.concatenate([at(lo(v), v), at(hi(v), v)[::-1]])

    under, over = (lambda v: core(v) - H), (lambda v: core(v) + H)
    b.path(strip(under, over, 0, 2 * math.pi), color=None, fill=tint("series1", 0.8), layer=0)
    b.path(strip(under, over, 2 * math.pi, END), color=None, fill=tint("series1", 0.8), layer=0)
    both = strip(lambda v: core(v + 2 * math.pi) - H, over, 0, END - 2 * math.pi)
    b.path(both, color=None, fill=tint("series1", 0.45), layer=0)
    b.path(strip(under, over, 0, END, 361), color="series1", width=style.VECTOR, dash="dashed", closed=True)
    b.point(MARK, color="series2", r=2.6)
    for p in (a, b):
        p.point((0, 0), color="ink", r=1.8)
        p.label((0, 0), "0", pos="below", size="footnotesize")
        p.view(-1.6, 1.6, -1.6, 1.6)
    a.caption = "a ring"
    b.caption = "a band that covers a part twice"
