"""N4, Chapter 1, fig:foe-saddle-node. The bifurcation diagram of y' = r + y^2.

The equilibria are y = -sqrt(-r) (a sink, since f_y = 2y < 0) and y = sqrt(-r) (a source) for r < 0, the one
point y = 0 for r = 0, and none for r > 0. The sinks are drawn solid, the sources dashed. Three phase lines, at
r = -1, 0 and 1, show the direction of the motion. The program checks the signs of f_y on the two branches and
the signs of f between and outside the equilibria at r = -1.
"""

import math

from mhb.figlib import WIDE, figure, style


def f(r, y):
    return r + y * y


for r in (-2.0, -1.0, -0.25):
    s = math.sqrt(-r)
    assert abs(f(r, s)) < 1e-12 and abs(f(r, -s)) < 1e-12 and 2 * (-s) < 0 < 2 * s
assert f(-1, 0) < 0 < f(-1, 1.5) and f(-1, -1.5) > 0 and f(1, 0) > 0

# The heights of the arrows on the three phase lines, one or two in each interval between equilibria.
ARROWS = {-1.0: (-1.35, 0.45, 1.35), 0.0: (-0.9, 0.9), 1.0: (-1.0, 0.45, 1.25)}
for r, ms in ARROWS.items():
    assert all(abs(f(r, m)) > 0.1 for m in ms)

ALT = ("A parabola opening to the left in the (r, y) plane, with its vertex at the origin. The lower half is "
       "solid, the upper half dashed. Three vertical phase lines at r = -1, 0 and 1. At r = -1 the arrows go up "
       "into the lower dot at -1, down from the upper dot at 1 toward the lower dot, and up away from the upper "
       "dot. At r = 0 there is one dot at the origin, with arrows up on both sides. At r = 1 the arrows all go up.")
H_IN = 2.3


@figure("n4-foe-saddle-node", size=(WIDE, H_IN), aspect="auto", alt=ALT)
def saddle_node(c):
    c.view(-2.4, 1.9, -1.75, 1.85)
    c.axes(-2.2, 1.4, -1.6, 1.6, xlabel="r", ylabel="y", xticks=[-2, -1, 1], yticks=[-1, 1], origin=(0, 0), halo=True)
    ys = [k / 100 for k in range(0, 149)]
    c.curve([(-y * y, -y) for y in ys], color="accent")
    c.curve([(-y * y, y) for y in ys], color="accent", dash="dashed")
    for r in (-1.0, 0.0, 1.0):
        x = r
        eq = [-math.sqrt(-r), math.sqrt(-r)] if r < 0 else ([0.0] if r == 0 else [])
        if r != 0:
            c.segment((x, -1.6), (x, 1.6), color="muted", width=style.CONSTR)
        for m in ARROWS[r]:
            d = 0.11 if f(r, m) > 0 else -0.11
            c.arrow((x, m - d), (x, m + d), color="ink", width=style.CURVE)
        for e in eq:
            c.point((x, e), color="ink", hollow=(e > 0 or r == 0), r=2.2)
    c.label((-1.0, -1.0), r"\text{sink}", pos="above left", size="footnotesize", halo=True)
    c.label((-1.0, 1.0), r"\text{source}", pos="below left", size="footnotesize", halo=True)
