"""P7, Chapter 5, fig:mzes-argmax. A function M with its largest value 1 at 0, a band of the half height 0.2 around it, and
three functions M_n in the band. The program finds the highest points and checks that they lie where the theorem says.
"""

import math

from mhb.figlib import WIDE, figure, tint

HALF = 0.2


def limit(t):
    return 1.5 * math.exp(-t * t / 0.9) + 0.45 * math.exp(-(t - 2.3) ** 2 / 0.4) - 0.5


WAVES = [(1.3, 7.1, 0.4), (4.4, 6.3, 2.0), (2.5, 5.2, 4.1)]


def noisy(t, w):
    a, b, c = w
    return limit(t) + HALF * (0.55 * math.sin(b * t + c) + 0.42 * math.sin(2.3 * t + a))


GRID = [-2 + 0.01 * i for i in range(521)]
CUT = limit(0) - HALF
assert max(GRID, key=limit) == min(GRID, key=abs) and abs(limit(0) - 1) < 1e-3
TOPS = []
for w in WAVES:
    t = max(GRID, key=lambda s: noisy(s, w))
    TOPS.append((t, noisy(t, w)))
    assert limit(t) + HALF >= CUT and abs(t) < 0.6
assert max(limit(t) for t in GRID if abs(t) >= 0.6) + HALF < CUT + 0.001

ALT = ("A thick curve with its top at 0 and a lower hill near 2.3, inside a tinted band. Three thin wavy curves stay in the "
       "band. A horizontal line marks the highest point of the lower edge of the band. The highest points of the three thin "
       "curves lie near 0, above this line.")


@figure("p7-mzes-argmax", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def argmax(c):
    pts = GRID[::4]
    c.region([(t, limit(t) + HALF) for t in pts] + [(t, limit(t) - HALF) for t in reversed(pts)])
    c.axes(-2, 3.2, -0.75, 1.3, xlabel="\\theta", ylabel="", xticks=[], yticks=[], over=0.08, zero="", origin=(-2, -0.75))
    c.label((0, -0.75), "\\theta_0", pos="below", size="footnotesize")
    c.helper((0, -0.75), (0, limit(0)))
    c.curve([(t, limit(t)) for t in pts], width=1.6)
    for w, top in zip(WAVES, TOPS):
        c.curve([(t, noisy(t, w)) for t in GRID[::3]], color="ink", width=0.5)
        c.point(top, r=1.5)
    c.segment((-2, CUT), (3.2, CUT), color="ink", width=0.6, dash="dashed")
