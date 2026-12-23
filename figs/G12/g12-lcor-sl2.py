"""G12, Chapter 4, fig:lcor-sl2.

(a) SL(2, R) as an open solid torus. (b) Its universal covering group as an infinite solid cylinder.

The program checks that the matrix R(t) S with S = exp of a symmetric matrix of trace 0 determines t and S, on a sample of
points, and that one turn of t leads back to the same matrix.
"""

import math

import numpy as np

from g12glieakit import Scene
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint


def point(t, x, y):
    w, q = np.linalg.eigh([[x, y], [y, -x]])
    return np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]) @ (q @ np.diag(np.exp(w)) @ q.T)


rng = np.random.default_rng(3)
for t, x, y in rng.uniform(-1.5, 1.5, size=(60, 3)):
    (a, b), (c, d) = m = point(t, x, y)
    assert math.isclose(math.atan2(c - b, a + d), t) and np.allclose(point(t + 2 * math.pi, x, y), m)
    u = point(-t, 0, 0) @ m
    assert np.allclose(u, u.T) and np.allclose(u, point(0, x, y))
BIG, TUBE, RAD, STEP = 1.0, 0.40, 0.55, 1.0
ALT = ("On the left a solid torus with a dashed circle in the middle of the tube and one point I on it. On the right a "
       "vertical cylinder with a dashed axis. Four discs cut it at equal distances, and the point in the middle of each "
       "disc is marked. An arrow shows one step from a disc to the next one.")


@figure("g12-lcor-sl2", size=(FULL, 2.6), panels=2, ratios=(1.35, 1.0), share=False, view=(-90, 34), alt=ALT)
def sl2(l, r):
    f = lambda a, b, q=TUBE: ((BIG + q * math.cos(b)) * math.cos(a), (BIG + q * math.cos(b)) * math.sin(a), q * math.sin(b))
    s = Scene(l)
    s.surface(f, np.linspace(0, 2 * math.pi, 49), np.linspace(0, 2 * math.pi, 19), "ink", k=(0.74, 0.96))
    s.draw()
    l.path([f(a, 0, 0) for a in np.linspace(0, 2 * math.pi, 120)], closed=True, color="accent", width=1.3, dash="dashed")
    a = math.radians(-90)
    l.path([f(a, b) for b in np.linspace(0, 2 * math.pi, 40)], closed=True, color="ink", width=0.7,
           fill=tint("accent", 0.8), opacity=0.8)
    l.point(f(a, 0, 0), "I", pos="right", gap=3, r=2.0)
    ring = lambda z: [(RAD * math.cos(t), RAD * math.sin(t), z) for t in np.linspace(0, 2 * math.pi, 60)]
    top, low = 3.45 * STEP, -0.45 * STEP
    front = [(RAD * math.cos(t), RAD * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 30)]
    r.path([(x, y, low) for x, y in front] + [(x, y, top) for x, y in front[::-1]], closed=True, color=None,
           fill=tint("ink", 0.92))
    for x in (-RAD, RAD):
        r.path([(x, 0, low), (x, 0, top)], color="ink", width=0.7)
        for z0, z1 in ((low, low - 0.35), (top, top + 0.35)):
            r.path([(x, 0, z0), (x, 0, z1)], color="ink", width=0.7, dash="dotted")
    for n in range(4):
        r.path(ring(n * STEP), closed=True, color="ink", width=0.6, fill=tint("accent", 0.8))
    r.path([(0, 0, low - 0.35), (0, 0, top + 0.35)], color="accent", width=1.2, dash="dashed")
    for n in range(4):
        r.point((0, 0, n * STEP), r=2.0)
    r.path([(RAD + 0.3, 0, STEP), (RAD + 0.3, 0, 2 * STEP)], color="ink", width=0.8, arrow="->")
    r.text((RAD + 0.3, 0, 1.5 * STEP), "one turn", pos="right", gap=4, size="footnotesize")
    l.caption, r.caption = r"$SL(2, \mathbb{R})$", r"$\widetilde{SL}(2, \mathbb{R})$"
