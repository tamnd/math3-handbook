"""G27, Chapter 3, fig:stch-order. Four compactifications of (0, 1) in their order.

From left to right: beta(0, 1), drawn as the interval with a cloud at each end for its remainder; the closure S of the
curve t -> (t, sin(1/t)); the interval [0, 1]; the circle S^1. The arrows are the maps of the order: the extension of the
embedding into S, the first coordinate S -> [0, 1], and t -> (cos 2 pi t, sin 2 pi t) from [0, 1] to S^1. The program
samples the curve with u = 1/t from 1 to 40 in steps of 0.05 and checks that the first coordinate maps the samples
injectively into (0, 1], and that the map to the circle sends 0 and 1 to the same point but is injective on the
samples in (0, 1).
"""

import math

from mhb.figlib import FULL, figure

X0, W, H = 3.0, 2.0, 0.8  # the panel of S: t in (0, 1] goes to x = X0 + W t, y = H sin(1/t)
CX, R = 9.3, 0.6          # the circle

US = [1.0 + 0.05 * k for k in range(int((40.0 - 1.0) / 0.05) + 1)]
TS = [1.0 / u for u in US]
PTS = [(X0 + W * t, H * math.sin(1.0 / t)) for t in TS]
assert all(0.0 < t <= 1.0 for t in TS)
assert all(a > b for a, b in zip(TS, TS[1:]))  # the first coordinate is injective on the samples


def to_circle(t):
    return (math.cos(2 * math.pi * t), math.sin(2 * math.pi * t))


assert math.dist(to_circle(0.0), to_circle(1.0)) < 1e-12
CIRC = [to_circle(t) for t in TS[1:]]  # the samples in (0, 1)
assert min(math.dist(p, q) for p, q in zip(CIRC, CIRC[1:])) > 0.0

ALT = ("Four pictures in a row joined by three arrows that point to the right. First, a segment with a small shaded "
       "cloud at each end, labelled beta of (0, 1). Second, the graph of sine of 1 over t with its vertical segment at "
       "the left, labelled S. Third, a closed segment from 0 to 1. Fourth, a circle with one marked point.")


def cloud(c, x):
    pts = [(x + 0.13 * math.cos(a), 0.42 * math.sin(a)) for a in [2 * math.pi * k / 48 for k in range(48)]]
    c.region(pts, color="accent", edge="accent")


@figure("g27-stch-order", size=(FULL * 0.95, 1.45), panels=1, alt=ALT)
def plot(c):
    c.segment((0.13, 0.0), (1.87, 0.0), color="ink", width=1.0)
    cloud(c, 0.0)
    cloud(c, 2.0)
    c.label((1.0, -0.95), r"\beta(0, 1)", pos="below", size="footnotesize")
    c.arrow((2.3, 0.0), (2.8, 0.0))
    c.curve(PTS, color="ink", width=0.5)
    c.segment((X0, -H), (X0, H), color="accent", width=1.4)
    c.point(PTS[0], r=1.8, color="accent")
    c.label((X0 + W / 2, -0.95), "S", pos="below", size="footnotesize")
    c.arrow((5.25, 0.0), (5.75, 0.0))
    c.segment((6.05, 0.0), (7.65, 0.0), color="ink", width=1.0)
    c.point((6.05, 0.0), r=1.8, color="accent")
    c.point((7.65, 0.0), r=1.8, color="accent")
    c.label((6.05, 0.0), "0", pos="below", size="footnotesize")
    c.label((7.65, 0.0), "1", pos="below", size="footnotesize")
    c.label((6.85, -0.95), "[0, 1]", pos="below", size="footnotesize")
    c.arrow((7.95, 0.0), (8.45, 0.0))
    c.circle((CX, 0.0), R, color="ink")
    c.point((CX + R, 0.0), r=1.8, color="accent")
    c.label((CX, -0.95), "S^1", pos="below", size="footnotesize")
    c.view(-0.25, 10.05, -1.35, 0.95)
