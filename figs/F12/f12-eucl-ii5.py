"""F12, Chapter 3, fig:eucl-ii5. The figure of Elements II.5 (Heath 1908, vol. I, p. 382): AB is cut equally at
C and unequally at D. On CB stands the square CEFB with its diagonal BE; the line through D parallel to CE meets
BE at H, and the line KM through H is parallel to AB. The rectangle AH equals the gnomon, and the gnomon with the
square on LH (equal to CD) makes the square on CB. The program checks the areas."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

AB, AD = 4.0, 3.0
A, B = (0.0, 0.0), (AB, 0.0)
C, D = (AB / 2, 0.0), (AD, 0.0)
h = AB / 2  # side of the square on CB
E, F = (C[0], -h), (B[0], -h)
H = (D[0], -(B[0] - D[0]))  # on BE: the diagonal from B(4, 0) to E(2, -2)
assert abs((H[0] - B[0]) * (E[1] - B[1]) - (H[1] - B[1]) * (E[0] - B[0])) < 1e-12
K, L, M = (0.0, H[1]), (C[0], H[1]), (B[0], H[1])
G = (D[0], -h)
rect = AD * (AB - AD)  # AD times DB
small = (D[0] - C[0]) ** 2  # square on CD, equal to the square LEGH
assert abs((L[1] - E[1]) - (H[0] - L[0])) < 1e-12 and abs(H[0] - L[0] - (D[0] - C[0])) < 1e-12
gnomon = h * h - small
assert abs(rect - gnomon) < 1e-12 and abs(rect + small - (AB / 2) ** 2) < 1e-12

ALT = ("A segment AB with its midpoint C and a point D between C and B. Below CB stands a square CEFB with the "
       "diagonal BE. A vertical line from D meets BE at H and the lower side at G. A horizontal line through H "
       "runs from K below A to M on BF and meets CE at L. The rectangle AKHD has a dashed colored outline. The "
       "gnomon, the square CEFB without the small square LEGH, is tinted.")


@figure("f12-eucl-ii5", size=(3.4, 2.1), aspect="equal", alt=ALT)
def draw(cv):
    cv.region([C, B, F, G, H, L], color="series2")
    cv.polygon([C, B, F, E], color="ink", width=style.CURVE)
    cv.segment(A, B, color="ink", width=style.CURVE)
    cv.segment(A, K, color="ink", width=style.VECTOR)
    cv.segment(K, M, color="ink", width=style.VECTOR)
    cv.segment(D, G, color="ink", width=style.VECTOR)
    cv.segment(B, E, color="muted", width=style.CTRL, dash="dashed")
    cv.polygon([A, D, H, K], color="series1", width=style.CURVE, dash="dashed")
    for p, n, pos in ((A, "A", "above left"), (C, "C", "above"), (D, "D", "above"), (B, "B", "above right"),
                      (E, "E", "below left"), (G, "G", "below"), (F, "F", "below right"), (K, "K", "left"),
                      (L, "L", "above left"), (H, "H", "below right"), (M, "M", "right")):
        cv.point(p, n, pos=pos, r=1.2)
