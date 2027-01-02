"""C24, Chapter 4, fig:stbz-regions. The stabilizing gains of a pair of size two (Section 4.8).

A has the rows (1, 1) and (0, 2), b = e_2, and u = k_1 x_1 + k_2 x_2. Then det(sI - A - bK) = s^2 + a_1 s + a_2 with
a_1 = -(3 + k_2) and a_2 = 2 + k_2 - k_1. By the test of Section 1.6 for degree 2, the closed loop is Hurwitz if and
only if a_1 > 0 and a_2 > 0. So the region is bounded by the lines k_2 = -3 and k_1 = 2 + k_2. The program checks the
coefficients against numpy at sample gains, checks the region on a grid against the roots, and checks that the
labels sit off the two lines.
"""

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[1.0, 1.0], [0.0, 2.0]])
b = np.array([[0.0], [1.0]])


def coeffs(k1, k2):
    return -(3 + k2), 2 + k2 - k1


rng = np.random.default_rng(4)
for k1, k2 in rng.uniform(-9, 4, size=(50, 2)):
    c = np.poly(A + b @ np.array([[k1, k2]]))
    assert np.allclose(c, [1, *coeffs(k1, k2)])
for k1 in np.linspace(-9, 3, 49):
    for k2 in np.linspace(-9, 2, 45):
        a1, a2 = coeffs(k1, k2)
        if min(abs(a1), abs(a2)) < 1e-9:
            continue
        roots = np.linalg.eigvals(A + b @ np.array([[k1, k2]]))
        assert (roots.real.max() < 0) == (a1 > 0 and a2 > 0)

# the marked gain gives (s + 1)(s + 2)
KM = (-6.0, -6.0)
assert coeffs(*KM) == (3.0, 2.0)

X0, X1, Y0, Y1 = -9.0, 3.0, -9.0, 2.5
REGION = [(-1, -3), (X0, -3), (X0, Y0), (Y0 + 2, Y0)]
LINE1 = ((X0, -3), (X1, -3))  # a_1 = 0
LINE2 = ((Y0 + 2, Y0), (X1, X1 - 2))  # a_2 = 0, k_2 = k_1 - 2

# label anchors and boxes (k1 range, k2 range); the boxes must not meet either line
LAB = {r"k_2 = -3": ((1.6, -2.3), (0.3, 2.9, -2.75, -1.85)),
       r"k_1 = 2 + k_2": ((-1.9, -7.2), (-3.7, -0.1, -7.65, -6.75)),
       r"(s + 1)(s + 2)": ((-6.6, -5.3), (-8.5, -4.7, -5.75, -4.85))}


def meets(box, p, q, n=400):
    x0, x1, y0, y1 = box
    ts = np.linspace(0, 1, n)
    xs, ys = p[0] + ts * (q[0] - p[0]), p[1] + ts * (q[1] - p[1])
    return bool(((xs >= x0) & (xs <= x1) & (ys >= y0) & (ys <= y1)).any())


for name, (_, box) in LAB.items():
    assert not meets(box, *LINE1) and not meets(box, *LINE2), name

ALT = ("A plane with the gain k_1 across and k_2 up. The horizontal line k_2 = -3 and the slanted line k_1 = 2 + k_2 "
       "meet at the point (-1, -3). The shaded region below the first line and to the left of the second line is the "
       "set of gains that make the closed loop stable. A dot at (-6, -6) inside it marks the gain with the "
       "characteristic polynomial (s + 1)(s + 2).")


@figure("c24-stbz-regions", size=(0.62 * FULL, 2.6), alt=ALT)
def regions(ax):
    ax.view(X0 - 0.6, X1 + 1.2, Y0 - 0.6, Y1 + 1.0)
    ax.region(REGION, color="accent")
    ax.axes(X0, X1, Y0, Y1, xlabel="k_1", ylabel="k_2", xticks=[-6, -3], yticks=[-6], over=0.4,
            halo=["x-6", "x-3", "y-6"])
    ax.segment(*LINE1, color="ink")
    ax.segment(*LINE2, color="ink")
    ax.point(KM)
    for name, (p, _) in LAB.items():
        ax.label(p, name, pos="center")
