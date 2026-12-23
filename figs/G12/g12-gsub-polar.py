"""G12, Chapter 3, fig:gsub-polar.

(a) A solid torus, cut open, with its middle circle K = SO(2). Each disc is a copy of the space p. (b) The space p with the
curves tr e^X = 3, 6 and 12.

The program checks for random (x, y) that tr e^X = 2 cosh sqrt(x^2 + y^2) and det e^X = 1, by the eigenvalues, and that the
three radii belong to 3, 6 and 12.
"""

import math

import numpy as np

from g12glieakit import Scene
from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

rng = np.random.default_rng(9)
for x, y in rng.normal(size=(100, 2)):
    w, q = np.linalg.eigh([[x, y], [y, -x]])
    e = q @ np.diag(np.exp(w)) @ q.T
    assert math.isclose(np.trace(e), 2 * math.cosh(math.hypot(x, y)), rel_tol=1e-9)
    assert math.isclose(np.linalg.det(e), 1, abs_tol=1e-7)
RADII = [(3, math.acosh(1.5)), (6, math.acosh(3)), (12, math.acosh(6))]
for tr, rad in RADII:
    assert math.isclose(2 * math.cosh(rad), tr)
BIG, TUBE, CUT = 1.0, 0.42, 32.0
ALT = ("On the left a solid torus with a piece cut out at the front, so that two round discs are visible. A circle runs "
       "through the centers of the discs. On the right three circles around the origin of a plane, marked 3, 6 and 12.")


@figure("g12-gsub-polar", size=(FULL, 2.45), panels=2, ratios=(1.35, 1.0), share=False, view=(-90, 38), alt=ALT)
def polar(l, r):
    f = lambda a, b, q=TUBE: ((BIG + q * math.cos(b)) * math.cos(a), (BIG + q * math.cos(b)) * math.sin(a), q * math.sin(b))
    a0, a1 = math.radians(-90 + CUT), math.radians(270 - CUT)
    ring = np.linspace(0, 2 * math.pi, 37)
    s = Scene(l)
    s.surface(f, np.linspace(a0, a1, 41), np.linspace(0, 2 * math.pi, 19), "ink", k=(0.72, 0.96))
    s.draw()
    for a in (a0, a1):
        l.path([f(a, b) for b in ring], closed=True, color="ink", width=0.7, fill=tint("accent", 0.75))
    l.path([f(a, 0, 0) for a in np.linspace(a0, a1, 80)], color="accent", width=0.9, dash="dashed")
    l.path([f(a, 0, 0) for a in np.linspace(a1 - 2 * math.pi, a0, 20)], color="accent", width=1.6)
    for a in (a0, a1):
        l.point(f(a, 0, 0), r=1.5)
    l.label(f(math.radians(-90), 0, 0), "K", pos="below", gap=4, color="accent")
    r.path([(-2.8, 0), (3.0, 0)], color="ink", width=0.6, arrow="->")
    r.path([(0, -2.7), (0, 3.0)], color="ink", width=0.6, arrow="->")
    r.label((3.0, 0), "x", pos="below", gap=3)
    r.label((0, 3.0), "y", pos="right", gap=3)
    for tr, rad in RADII:
        r.circle((0, 0), rad, color="accent", width=1.1)
        c = rad * math.cos(math.radians(45))
        r.label((c, c), str(tr), pos="above right", gap=1.5, size="footnotesize")
    r.point((0, 0), r=1.7)
