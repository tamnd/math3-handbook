"""F12, Chapter 8, fig:ancl-product. Descartes' two constructions at the start of La Geometrie (1637, p. 298),
drawn after the facsimile in Smith and Latham 1925, p. 4. Left: the product. The points D, A, B lie on one line
with AB = 1; a second line from B carries C and E; DE is parallel to AC, and then BE = BD . BC. Right: the square
root. On the line FH the segment FG is 1 and GH is the given length; the half circle on FH has its centre K, and
the perpendicular to FH at G meets it at I, so that GI is the square root of GH. The program checks both lengths."""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

# Left panel: the product BD . BC with the unit AB.
BD, BC, TH = 1.8, 1.5, math.radians(128.0)
B = (0.0, 0.0)
A = (-1.0, 0.0)
D = (-BD, 0.0)
U = (math.cos(TH), math.sin(TH))
C = (BC * U[0], BC * U[1])
# E is where the line through D parallel to AC meets the line BC: solve D + s (C - A) = t U.
ca = (C[0] - A[0], C[1] - A[1])
det = ca[0] * (-U[1]) - (-U[0]) * ca[1]
s = ((0 - D[0]) * (-U[1]) - (-U[0]) * (0 - D[1])) / det
E = (D[0] + s * ca[0], D[1] + s * ca[1])
BE = math.hypot(*E)
assert math.isclose(BE, BD * BC) and math.isclose(BE, 2.7)
# E lies on the ray from B through C, beyond C.
assert math.isclose(E[0] * U[1] - E[1] * U[0], 0.0, abs_tol=1e-12) and E[0] * U[0] + E[1] * U[1] > BC

# Right panel: the square root of GH with the unit FG.
GH = 2.5
F = (0.0, 0.0)
G = (1.0, 0.0)
H = (1.0 + GH, 0.0)
K = ((F[0] + H[0]) / 2, 0.0)
R = (H[0] - F[0]) / 2
I = (G[0], math.sqrt(R * R - (G[0] - K[0]) ** 2))
assert math.isclose(I[1], math.sqrt(GH)) and math.isclose(math.hypot(I[0] - K[0], I[1]), R)

ALT = ("Two panels. Left: a horizontal line with the points D, A and B from left to right, where AB is marked 1. "
       "From B a second line rises to the upper left through C to E. The segments AC and DE are drawn, and they are "
       "parallel. Right: a horizontal segment from F through G and K to H, with FG marked 1. A half circle stands on "
       "FH with its centre K. A vertical segment rises from G to the point I on the half circle.")


@figure("f12-ancl-product", size=(5.2, 2.1), panels=2, aspect="equal", share=True, ratios=(1.0, 1.35), alt=ALT)
def draw(c1, c2):
    c1.segment((D[0] - 0.3, 0.0), (0.3, 0.0), color="ink", width=style.VECTOR)
    c1.segment(B, (E[0] + 0.25 * U[0], E[1] + 0.25 * U[1]), color="ink", width=style.VECTOR)
    c1.segment(A, C, color="series1", width=style.CURVE)
    c1.segment(D, E, color="series1", width=style.CURVE)
    c1.point(D, "D", pos="below")
    c1.point(A, "A", pos="below")
    c1.point(B, "B", pos="below right")
    c1.point(C, "C", pos="right")
    c1.point(E, "E", pos="right")
    c1.label(((A[0] + B[0]) / 2, 0.0), "1", pos="above", size="footnotesize")

    c2.arc(K, R, 0.0, 180.0, color="series2", width=style.CURVE)
    c2.segment(F, H, color="ink", width=style.VECTOR)
    c2.segment(G, I, color="series1", width=style.CURVE)
    c2.right_angle(G, H, I)
    c2.point(F, "F", pos="below")
    c2.point(G, "G", pos="below")
    c2.point(K, "K", pos="below")
    c2.point(H, "H", pos="below")
    c2.point(I, "I", pos="above left")
    c2.label(((F[0] + G[0]) / 2, 0.0), "1", pos="above", size="footnotesize")
