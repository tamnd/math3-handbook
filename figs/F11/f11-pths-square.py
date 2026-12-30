"""F11, Chapter 2, fig:pths-square. A loop that runs twice around a hole, and a square of paths with a filling.

Left: the plane with a hole at the origin O, and the base point a on a circle around O. The loop starts at a, runs
twice around O while its radius dips and comes back, and closes at a. The program checks that it is closed and that
its winding number around O is 2, while the path that stands still at a has winding number 0. Right: four paths
p : a = b, q : b = d, r : a = c and s : c = d. The program checks the ends of each side and that the two ways p, q
and r, s both run from a to d, so that a filling is a 2-path between two paths with the same ends.
"""

import numpy as np

from f11pths import bezier, mid_arrow, trans, winding
from mhb.figlib import figure

W, H = 4.55, 2.05
O, R, A0 = np.array([1.1, 1.0]), 0.72, np.radians(-35)
th = A0 + np.linspace(0, 4 * np.pi, 241)
rad = R * (1 - 0.24 * np.sin((th - A0) / 2) ** 2)
twice = np.stack([O[0] + rad * np.cos(th), O[1] + rad * np.sin(th)], axis=1)
a = twice[0]
assert np.allclose(twice[0], twice[-1]) and np.isclose(np.hypot(*(a - O)), R)
assert winding(twice[:-1], O) == 2
assert winding(np.tile(a, (3, 1)), O) == 0                     # the path that stands still at a
assert min(np.hypot(*(twice - O).T)) > 0.5 * R                   # the loop keeps clear of the hole

SA, SB, SC, SD = (2.85, 0.3), (4.25, 0.3), (2.85, 1.7), (4.25, 1.7)
p = bezier(SA, (3.55, 0.12), SB)
q = bezier(SB, (4.43, 1.0), SD)
r = bezier(SA, (2.67, 1.0), SC)
s = bezier(SC, (3.55, 1.88), SD)
way1, way2 = trans(p, q), trans(r, s)
assert np.allclose(way1[0], way2[0]) and np.allclose(way1[-1], way2[-1])
assert np.allclose(way1[0], SA) and np.allclose(way1[-1], SD)
ALT = ("Two parts. Left: a grey plane with a small white hole in the middle. A curve starts at a point a, runs "
       "twice around the hole and comes back to a; it is labelled l composed with l. The point a is also labelled "
       "refl a, the path that stands still. Right: a square with corners a at the lower left, b at the lower right, "
       "c at the upper left and d at the upper right. Its sides are the paths p from a to b, q from b to d, r from a "
       "to c and s from c to d. The inside is shaded, with an arrow alpha across it from the corner at b toward the "
       "corner at c.")


@figure("f11-pths-square", size=(W, H), alt=ALT)
def square(c):
    c.view(0, W, 0, H)
    c.region([(0.05, 0.08), (2.15, 0.08), (2.15, 1.92), (0.05, 1.92)], color="muted", k=0.88)
    c.circle(O, 0.1, color="muted", width=0.5, fill="white")
    c.curve(twice, color="series1", width=0.9)
    mid_arrow(c, twice, color="series1", at=0.3)
    mid_arrow(c, twice, color="series1", at=0.8)
    c.label(twice[60], r"\ell \bullet \ell", pos="above left", color="series1", size="footnotesize", halo=True)
    c.point(a, "a", pos="right", color="series2")
    c.label(a, r"\mathrm{ref\mkern1mu l}_a", pos="below right", color="series2", size="footnotesize", gap=4.0)

    c.region(np.vstack([p, q[1:], s[::-1][1:], r[::-1][1:]]), color="series1", k=0.85)
    for cur, t, pos in ((p, "p", "below"), (q, "q", "right"), (r, "r", "left"), (s, "s", "above")):
        c.curve(cur, color="ink", width=0.8)
        mid_arrow(c, cur)
        c.label(cur[len(cur) // 2], t, pos=pos, size="footnotesize")
    c.arrow((3.85, 0.7), (3.25, 1.3), color="series1", width=0.8)
    c.label((3.55, 1.0), r"\alpha", pos="above right", color="series1", gap=3.0)
    c.points([SA, SB, SC, SD], ["a", "b", "c", "d"], pos=["below left", "below right", "above left", "above right"])
