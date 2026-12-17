"""G2, Chapter 12, fig:erl-hierarchy. The chain E(2) < Sim(2) < AGL_2 < PGL_3 with the invariants of each group.

Each group has one sample map, written as a 3 x 3 matrix that acts on the chart z = 1: a motion, the similarity
u -> 2u, the shear (x, y) -> (x + y, y) and the projective map [x : y : z] -> [z : y : x + z]. The program checks, for
each row of the figure, that the sample map of the row keeps the invariants that the row adds, and that the sample map
of the row above does not keep them; and that all four maps keep collinearity and the cross ratio.
"""

import math

import numpy as np

from mhb.figlib import figure, tint

a = math.radians(40)
MAPS = {"E": np.array([[math.cos(a), -math.sin(a), 0.3], [math.sin(a), math.cos(a), -0.2], [0, 0, 1]]),
        "Sim": np.diag([2.0, 2.0, 1.0]),
        "Aff": np.array([[1.0, 1.0, 0], [0, 1.0, 0], [0, 0, 1.0]]),
        "Proj": np.array([[0, 0, 1.0], [0, 1.0, 0], [1.0, 0, 1.0]])}


def act(g, u):
    x = g @ np.array([u[0], u[1], 1.0])
    return x[:2] / x[2]


def length(g):
    p, q = act(g, (0.1, 0.2)), act(g, (0.4, 0.6))
    return abs(np.linalg.norm(p - q) - 0.5) < 1e-12


def angle(g):
    o, p, q = act(g, (0.1, 0.1)), act(g, (0.6, 0.1)), act(g, (0.1, 0.5))
    return abs((p - o) @ (q - o)) < 1e-12


def midpoint(g):
    p, q = (0.2, 0.3), (0.6, 0.1)
    return np.allclose(act(g, ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)), (act(g, p) + act(g, q)) / 2)


def cross_ratio(g):
    ts = (0.0, 0.2, 0.5, 0.7)
    d = np.array([0.3, 0.4])
    pts = [act(g, np.array([0.1, 0.1]) + t * d) for t in ts]
    s = [(p - pts[0]) @ (pts[1] - pts[0]) / ((pts[1] - pts[0]) @ (pts[1] - pts[0])) for p in pts]
    line = all(abs((p - pts[0])[0] * (pts[1] - pts[0])[1] - (p - pts[0])[1] * (pts[1] - pts[0])[0]) < 1e-12
               for p in pts)
    return line and abs(cr(*s) - cr(*ts)) < 1e-12


def cr(a, b, c, e):
    return (c - a) * (e - b) / ((c - b) * (e - a))


assert length(MAPS["E"]) and not length(MAPS["Sim"])
assert angle(MAPS["Sim"]) and not angle(MAPS["Aff"])
assert midpoint(MAPS["Aff"]) and not midpoint(MAPS["Proj"])
assert all(cross_ratio(g) for g in MAPS.values())

ROWS = [(r"\mathrm{PGL}_3(\mathbb{R})", "lines, incidence, the cross ratio"),
        (r"\mathrm{AGL}_2(\mathbb{R})", "and parallel lines, midpoints, ratios of areas"),
        (r"\mathrm{Sim}(2)", "and angles, ratios of lengths"),
        (r"\mathrm{E}(2)", "and lengths, areas")]

ALT = ("Four boxes in a column, joined by arrows that point up. From the bottom: E(2), Sim(2), AGL2 and PGL3. Beside "
       "each box is a list of invariants. PGL3: lines, incidence, the cross ratio. AGL2: also parallel lines, "
       "midpoints and ratios of areas. Sim(2): also angles and ratios of lengths. E(2): also lengths and areas.")

W, H, STEP = 2.2, 0.62, 1.0


@figure("g2-erl-hierarchy", size=(4.7, 2.3), alt=ALT)
def hierarchy(c):
    for k, (group, words) in enumerate(ROWS):
        y = (len(ROWS) - 1 - k) * STEP
        c.rounded_rect(0, y, W, y + H, 0.1, color="accent", width=0.8, fill=tint("accent", 0.88))
        c.label((W / 2, y + H / 2), group, pos="center")
        c.text((W + 0.3, y + H / 2), words, pos="right", size="small")
        if k < len(ROWS) - 1:
            c.arrow((W / 2, y - STEP + H + 0.06), (W / 2, y - 0.06), width=0.6)
