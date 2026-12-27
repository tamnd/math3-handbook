"""G16, Chapter 11, fig:hofr-ellipsoid. Sets of R^4 drawn by the two areas u_j = pi |z_j|^2.

In these coordinates the ellipsoid E(a, b) is the triangle u_1/a + u_2/b < 1, the polydisc P(a, b) is the rectangle
(0, a) x (0, b), and the cylinder Z with pi r^2 = a is the strip u_1 < a. The program asserts the inclusions that the
caption states: B(2) in E(2, 12) in Z(2), and B(1) in P(1, 1) in B(2), by tests on a grid of points.
"""

import numpy as np

from mhb.figlib import figure

ellipsoid = lambda u1, u2, a, b: u1 / a + u2 / b < 1
polydisc = lambda u1, u2, a, b: (u1 < a) & (u2 < b)
g = np.linspace(0, 14, 701)
U1, U2 = np.meshgrid(g, g)
assert not np.any(ellipsoid(U1, U2, 2, 2) & ~ellipsoid(U1, U2, 2, 12))
assert not np.any(ellipsoid(U1, U2, 2, 12) & ~(U1 < 2))
assert not np.any(ellipsoid(U1, U2, 1, 1) & ~polydisc(U1, U2, 1, 1))
assert not np.any(polydisc(U1, U2, 1, 1) & ~ellipsoid(U1, U2, 2, 2))
assert np.any(ellipsoid(U1, U2, 2, 12) & ~ellipsoid(U1, U2, 2, 2))

ALT = ("Two panels with axes u_1 and u_2. In the first, a gray vertical strip of width 2 that starts at the "
       "vertical axis and goes up out of the panel. Inside it a tall blue triangle with corners at 0, at 2 on the "
       "horizontal axis and at 12 on the vertical axis, and a small dashed triangle with the corner 2 on both axes. "
       "In the second, a blue unit square, a dashed triangle with corners at 1 on both axes inside it, and an orange "
       "triangle with corners at 2 on both axes around it.")


@figure("g16-hofr-ellipsoid", size=(5.0, 2.5), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    a.region([(0, 0), (2, 0), (2, 13.2), (0, 13.2)], color="muted", k=0.8)
    a.axes(0, 3.2, 0, 13.2, xlabel="u_1", ylabel="u_2", xticks=(1, 2, 3), yticks=(2, 4, 6, 8, 10, 12), zero="0",
           over=0.8)
    a.polygon([(0, 0), (2, 0), (0, 12)], color="series1", width=1.3)
    a.polygon([(0, 0), (2, 0), (0, 2)], color="ink", width=0.9, dash="dashed")
    a.view(-0.8, 3.9, -1.6, 15.5)
    b.axes(0, 2.4, 0, 2.4, xlabel="u_1", ylabel="u_2", xticks=(1, 2), yticks=(1, 2), zero="0", over=0.2)
    b.polygon([(0, 0), (2, 0), (0, 2)], color="series2", width=1.2)
    b.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="series1", width=1.3)
    b.polygon([(0, 0), (1, 0), (0, 1)], color="ink", width=0.9, dash="dashed")
    b.view(-0.45, 2.9, -0.35, 2.85)
