"""G16, Chapter 7, fig:delz-reduction. The triangle in the plane and as a section of the orthant of R^3.

With s_1 = a_1, s_2 = a_2 and s_3 = c - a_1 - a_2 the triangle goes to the part of the plane s_1 + s_2 + s_3 = c in
the orthant. The program asserts this for random points inside and outside, that the arrows are the inward normals,
and that the direction (1, 1, 1) of the circle N is the kernel of the map with the columns nu_1, nu_2, nu_3.
"""

import numpy as np

from mhb.figlib import figure, style

C = 1.0
NU = np.array([(1, 0), (0, 1), (-1, -1)])
OFFSET = np.array([0.0, 0.0, -C])
TRIANGLE = np.array([(0.0, 0.0), (C, 0.0), (0.0, C)])
s = lambda a: NU @ a - OFFSET
assert np.allclose([s(p) for p in TRIANGLE], [(0, 0, C), (C, 0, 0), (0, C, 0)])
assert np.allclose(np.ones(3) @ NU, 0) and np.linalg.matrix_rank(NU) == 2
rng = np.random.default_rng(5)
for a in rng.uniform(-1, 2, size=(500, 2)):
    assert np.isclose(s(a).sum(), C)
    assert (s(a).min() > 0) == (a[0] > 0 and a[1] > 0 and a[0] + a[1] < C)
SIDES = [(TRIANGLE[0] + TRIANGLE[2]) / 2, (TRIANGLE[0] + TRIANGLE[1]) / 2, (TRIANGLE[1] + TRIANGLE[2]) / 2]
CENTER = TRIANGLE.mean(axis=0)
for i, m in enumerate(SIDES):
    assert np.isclose(s(m)[i], 0) and NU[i] @ (CENTER - m) > 0

ALT = ("Two panels. On the left a shaded triangle at the corner of two axes a 1 and a 2, with three orange arrows from "
       "the middles of its sides into it, with the labels nu 1, nu 2 and nu 3. On the right three axes s 1, s 2 and "
       "s 3, dashed behind a shaded triangle whose corners lie on them, and an orange arrow from the middle of the "
       "triangle, with the label N.")


@figure("g16-delz-reduction", size=(4.9, 2.5), panels=2, view=(28, 20), alt=ALT)
def draw(a, b):
    a.region(TRIANGLE, color="series1", k=0.82)
    a.path([(0, 0), (1.4, 0)], color="ink", width=style.AXIS, arrow="->")
    a.path([(0, 0), (0, 1.4)], color="ink", width=style.AXIS, arrow="->")
    a.label((1.4, 0), "a_1", pos="below", size="footnotesize")
    a.label((0, 1.4), "a_2", pos="left", size="footnotesize")
    a.path(TRIANGLE, color="series1", width=1.4, closed=True)
    a.label((C, 0), "c", pos="below", size="footnotesize")
    a.label((0, C), "c", pos="left", size="footnotesize")
    for i, (m, where) in enumerate(zip(SIDES, ("left", "below", "above right"))):
        a.arrow(m, m + 0.24 * NU[i], color="series2", width=1.2)
        a.label(m, r"\nu_%d" % (i + 1), pos=where, size="footnotesize", color="series2")
    corners = np.array([s(p) for p in TRIANGLE])
    b.region(corners, color="series1", k=0.82)
    b.path(corners, color="series1", width=1.4, closed=True)
    for i, where in enumerate(("below", "below", "left")):
        e = np.eye(3)[i]
        b.path([0 * e, C * e], color="muted", width=style.CTRL, dash="dashed")
        b.path([C * e, 1.45 * e], color="ink", width=style.AXIS, arrow="->")
        b.label(1.45 * e, "s_%d" % (i + 1), pos=where, size="footnotesize")
    m = s(CENTER)
    b.point(m, color="series2", r=2.0)
    b.path([m, m + 0.45 * np.ones(3)], color="series2", width=1.4, arrow="->")
    b.label(m + 0.45 * np.ones(3), "N", pos="right", size="footnotesize", color="series2")
    a.caption = "the triangle"
    b.caption = "a section of the orthant"
