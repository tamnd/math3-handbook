"""D9, Chapter 9, fig:gsip-hermite. The normalized Hermite polynomials h_0 to h_4 on [-3, 3], cut at the heights
-3 and 3.

The program computes h_j by the recurrence h_{j+1} = (z h_j - sqrt(j) h_{j-1})/sqrt(j + 1) and checks it against
the closed forms h_2 = (z^2 - 1)/sqrt 2, h_3 = (z^3 - 3z)/sqrt 6 and h_4 = (z^4 - 6z^2 + 3)/sqrt 24. It checks
the orthonormality E[h_i h_j] = [i = j] for i, j <= 4 by quadrature against the Gaussian density, and that h_j has
j real zeros in (-3, 3).
"""

import math

from mhb.figlib import figure, style

Z0, Z1, Y0, Y1 = -3.0, 3.0, -3.0, 3.0


def h(j, z):
    a, b = 0.0, 1.0
    for i in range(j):
        a, b = b, (z * b - math.sqrt(i) * a) / math.sqrt(i + 1)
    return b


for z in [-2.7, -1.0, 0.0, 0.4, 2.2]:
    assert abs(h(2, z) - (z * z - 1) / math.sqrt(2)) < 1e-13
    assert abs(h(3, z) - (z ** 3 - 3 * z) / math.sqrt(6)) < 1e-13
    assert abs(h(4, z) - (z ** 4 - 6 * z * z + 3) / math.sqrt(24)) < 1e-12


def dens(z):
    return math.exp(-z * z / 2) / math.sqrt(2 * math.pi)


GRID = [-12 + 24 * i / 24000 for i in range(24001)]
for i in range(5):
    for j in range(5):
        s = sum(h(i, z) * h(j, z) * dens(z) for z in GRID) * (24 / 24000)
        assert abs(s - (i == j)) < 1e-9, (i, j, s)

ZS = [Z0 + (Z1 - Z0) * k / 600 for k in range(601)]
for j in range(5):
    shifted = [z + 0.0037 for z in ZS[:-1]]
    signs = sum(1 for a, b in zip(shifted, shifted[1:]) if h(j, a) * h(j, b) < 0)
    assert signs == j


def pieces(j):
    """The parts of the graph of h_j inside the box, cut where it leaves it."""
    out, cur = [], []
    for z in ZS:
        y = h(j, z)
        if Y0 <= y <= Y1:
            cur.append((z, y))
        elif cur:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


COLORS = ["ink", "series1", "series2", "series3", "series4"]
DASH = ["solid", "solid", "dashed", "dotted", "dash dot"]
# label positions: (z, j) on each curve, away from the others
SPOTS = {0: (-0.6, "above"), 1: (-2.0, "below right"), 2: (-1.95, "left"), 3: (1.0, "below"), 4: (0.25, "above right")}
for j, (z, _) in SPOTS.items():
    assert Y0 < h(j, z) < Y1

ALT = ("Five curves on the interval from -3 to 3. The constant 1, a straight line through 0, a parabola with its "
       "lowest point at 0, a cubic with three zeros, and a quartic with four zeros that has a local top at 0. The "
       "curves of higher degree turn more often near the middle.")


@figure("d9-gsip-hermite", size=(4.0, 2.8), aspect="auto", alt=ALT)
def draw(c):
    c.axes(Z0, Z1, Y0, Y1, xlabel="z", ylabel="", xticks=[-3, -2, -1, 1, 2, 3], yticks=[-2, -1, 2], over=0.25)
    for j in range(5):
        for p in pieces(j):
            c.curve(p, color=COLORS[j], width=style.CURVE, dash=DASH[j])
    for j, (z, pos) in SPOTS.items():
        c.label((z, h(j, z)), "h_%d" % j, pos=pos, color=COLORS[j], size="footnotesize", halo=True)
