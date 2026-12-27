"""G16, Chapter 11, fig:hofr-pentagons. The pentagon K with the diagonal path, and the turned pentagon T.

v_k = (cos 2 pi k/5, sin 2 pi k/5) and w_k = (cos(-pi/2 + 2 pi k/5), sin(-pi/2 + 2 pi k/5)); d = v_2 - v_0. The
program asserts that h_T(d) = |d| cos(pi/5) is attained exactly at w_3 and w_4, that h_T(-d) = |d| is attained only
at w_1, that the sum is the capacity 2 cos(pi/10)(1 + cos(pi/5)), and that the area of K is (5/2) sin(2 pi/5).
"""

import math

import numpy as np

from mhb.figlib import figure

ang = lambda k: 2 * math.pi * k / 5
V = np.array([(math.cos(ang(k)), math.sin(ang(k))) for k in range(5)])
W = np.array([(math.cos(-math.pi / 2 + ang(k)), math.sin(-math.pi / 2 + ang(k))) for k in range(5)])
d = V[2] - V[0]
nd = np.linalg.norm(d)
hd, hm = W @ d, W @ (-d)
assert math.isclose(nd, 2 * math.cos(math.pi / 10))
assert math.isclose(math.atan2(d[1], d[0]), 9 * math.pi / 10)
assert math.isclose(hd.max(), nd * math.cos(math.pi / 5))
assert [k for k in range(5) if math.isclose(hd[k], hd.max())] == [3, 4]
assert math.isclose(hm.max(), nd) and [k for k in range(5) if math.isclose(hm[k], hm.max())] == [1]
assert math.isclose(hd.max() + hm.max(), 2 * math.cos(math.pi / 10) * (1 + math.cos(math.pi / 5)))
assert math.isclose(hd.max() + hm.max(), 3.440955, abs_tol=1e-6)
area = 0.5 * abs(sum(V[k, 0] * V[(k + 1) % 5, 1] - V[(k + 1) % 5, 0] * V[k, 1] for k in range(5)))
assert math.isclose(area, 2.5 * math.sin(2 * math.pi / 5))

ALT = ("Two panels. In the first, a blue regular pentagon with the vertices v_0 to v_4 in counterclockwise "
       "order, v_0 at the middle height, and an orange segment with arrow tips at both ends from v_0 to v_2. In the "
       "second, the same pentagon turned by a quarter turn, with the vertices w_0 to w_4 and w_0 at the bottom "
       "vertex. Two arrows start at its center: one points to the vertex w_1, which is marked with an orange dot, and "
       "the opposite one points to the middle of the edge from w_3 to w_4, which is drawn thick in orange.")


@figure("g16-hofr-pentagons", size=(5.0, 2.5), panels=2, share=True, alt=ALT)
def draw(a, b):
    a.polygon(V, color="series1", width=1.2)
    a.arrow(V[0], V[2], color="series2", width=1.3, both=True)
    for k in range(5):
        a.point(V[k], label=f"v_{k}", pos=math.degrees(ang(k)), size="footnotesize")
    a.view(-1.35, 1.35, -1.3, 1.3)
    b.polygon(W, color="series1", width=1.2)
    b.path([W[3], W[4]], color="series2", width=2.4)
    u = d / nd
    b.arrow((0, 0), 0.6 * u, color="ink", width=1.0, label="d", pos="above")
    b.arrow((0, 0), -0.6 * u, color="ink", width=1.0, label="-d", pos="below")
    for k in range(5):
        b.point(W[k], label=f"w_{k}", pos=math.degrees(-math.pi / 2 + ang(k)), size="footnotesize",
                color="series2" if k == 1 else "ink")
    b.view(-1.35, 1.35, -1.3, 1.3)
