"""A6, Chapter 3, fig:proj-sphere. Tangent vectors on the sphere, and the stably free module K they give.

Left: the unit sphere with the tangent plane at a point s, a tangent vector v in it, the normal s itself, and a few
tangent vectors (-y, x, 0) along the equator. Right: the split exact sequence 0 -> K -> R^3 -> R -> 0 over
R = R[x, y, z]/(x^2 + y^2 + z^2 - 1), where the map R^3 -> R is (x y z) and the splitting R -> R^3 is
r -> r (x, y, z). So K + R = R^3 and K, the module of polynomial tangent vector fields, is stably free. The
program checks that s is on the sphere, that v and the equator vectors are orthogonal to their points, that
(x y z) composed with the splitting is x^2 + y^2 + z^2 = 1 at random points of the sphere, and that each w in R^3
splits as (w - (w.s) s) + (w.s) s with the first part tangent.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

VIEW = (-60.0, 20.0)
EYE = np.array([math.cos(math.radians(VIEW[1])) * math.cos(math.radians(VIEW[0])),
                math.cos(math.radians(VIEW[1])) * math.sin(math.radians(VIEW[0])), math.sin(math.radians(VIEW[1]))])
RIGHT = np.cross([0.0, 0.0, 1.0], EYE)
RIGHT = RIGHT / np.linalg.norm(RIGHT)
UP = np.cross(EYE, RIGHT)
PHI, BETA = math.radians(58), math.radians(35)  # s is 58 degrees from the eye, toward the upper right of the page
S = math.cos(PHI) * EYE + math.sin(PHI) * (math.cos(BETA) * RIGHT + math.sin(BETA) * UP)
U = np.cross([0.0, 0.0, 1.0], S)
U = U / np.linalg.norm(U)                     # east at s
W = np.cross(S, U)                            # north at s
V = 0.42 * (math.cos(math.radians(35)) * U + math.sin(math.radians(35)) * W)
assert abs(S @ S - 1) < 1e-12 and abs(S @ V) < 1e-12
EQ = [np.array([math.cos(t), math.sin(t), 0.0]) for t in np.radians([-150, -120, -90, -60, -30])]
for p in EQ:
    assert abs(p @ np.array([-p[1], p[0], 0.0])) < 1e-12
rng = np.random.default_rng(5)
for _ in range(100):
    s = rng.normal(size=3)
    s /= np.linalg.norm(s)
    assert abs(s @ s - 1) < 1e-12                  # (x y z) applied to r (x, y, z) gives r (x^2 + y^2 + z^2) = r
    w = rng.normal(size=3)
    t = w - (w @ s) * s
    assert abs(t @ s) < 1e-12 and np.allclose(t + (w @ s) * s, w)

ALT = ("Left: a sphere drawn as a circle with its equator, the back half dashed. At a point s in the upper front a "
       "tinted patch touches the sphere: the tangent plane T_s. An arrow v in the accent colour lies in the patch, "
       "and an arrow from s points straight out of the sphere, labelled s = (x, y, z). Short grey arrows along the "
       "front of the equator show the tangent vectors (-y, x, 0). Right: the sequence 0, K, R cubed, R, 0 with the "
       "map (x y z) from R cubed to R, and a curved arrow in the accent colour back from R to R cubed, labelled "
       "r maps to r (x, y, z). Under K the words: K is the set of tangent fields. At the bottom: K plus R is "
       "isomorphic to R cubed.")


@figure("a6-proj-sphere", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.45), view=VIEW, alt=ALT)
def sphere(left, right):
    c = left
    c.circle((0.0, 0.0), 1.0, color="ink", width=0.8)
    ts = np.linspace(0, 2 * math.pi, 181)
    eye = EYE

    def runs(t_ok):
        """The pieces of the equator on one side of the silhouette."""
        out, cur = [], []
        for t in ts:
            p = (math.cos(t), math.sin(t), 0.0)
            if t_ok(np.dot(p, eye)):
                cur.append(p)
            elif cur:
                out.append(cur)
                cur = []
        if cur:
            out.append(cur)
        return out
    for r in runs(lambda d: d >= 0):
        c.path(r, color="muted", width=0.5)
    for r in runs(lambda d: d < 0):
        c.path(r, color="muted", width=0.4, dash="dashed")
    for p in EQ:
        if p @ eye > 0.15:
            c.arrow3(p, p + 0.3 * np.array([-p[1], p[0], 0.0]), color="muted", width=0.5)
    h = 0.38
    c.polygon3([S + h * U + h * W, S - h * U + h * W, S - h * U - h * W, S + h * U - h * W], fill="accent", k=0.8,
               opacity=0.8, edge="muted")
    c.arrow3(S, S + 0.6 * S, color="ink", width=0.8)
    c.label(S + 0.6 * S, r"s = (x, y, z)", pos="right", size="footnotesize")
    c.arrow3(S, S + V, color="accent", width=1.0, label="v", pos="above")
    c.label(S + h * U - h * W, r"T_s", pos="right", color="accent", size="footnotesize")
    c.point(S, r=1.6)
    d = right
    xs = (0.0, 1.3, 2.9, 4.5, 5.8)
    for x, t in zip(xs, ("0", "K", r"R^3", "R", "0")):
        d.label((x, 0.0), t, pos="center")
    for a, b in zip(xs, xs[1:]):
        d.arrow((a + 0.3, 0.0), (b - 0.35, 0.0), width=0.7)
    d.label((3.7, 0.08), r"(x\ y\ z)", pos="above", size="footnotesize")
    d.path([(4.45, -0.25), (4.1, -0.85), (3.3, -0.85), (2.95, -0.28)], color="accent", width=0.8, arrow="->",
           smooth=True)
    d.label((3.7, -0.9), r"r \mapsto r\,(x, y, z)", pos="below", color="accent", size="footnotesize")
    d.label((2.9, -1.75), r"K \oplus R \cong R^3", pos="center")
    d.label((1.3, -0.4), r"K = \{\text{tangent fields}\}", pos="below", size="footnotesize")
