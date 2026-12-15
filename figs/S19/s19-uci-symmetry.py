"""S19, Chapter 5, fig:uci-symmetry (03-uci-reference.md).

The point P(theta) for theta = 35 degrees and its three images: the flip in the x-axis gives P(-theta), the flip in
the y-axis gives P(180 - theta), and the half turn gives P(180 + theta).
"""
from mhb.figlib import figure

from uci_draw import P, frame

T = 35
p = P(T)
images = {"-T": P(-T), "180-T": P(180 - T), "180+T": P(180 + T)}
assert max(abs(images["-T"][0] - p[0]), abs(images["-T"][1] + p[1])) < 1e-12
assert max(abs(images["180-T"][0] + p[0]), abs(images["180-T"][1] - p[1])) < 1e-12
assert max(abs(images["180+T"][0] + p[0]), abs(images["180+T"][1] + p[1])) < 1e-12


@figure("s19-uci-symmetry", size=(3.2, 3.0), alt="The unit circle with four points that form a rectangle. P of theta, for an acute angle theta, is in the first quadrant. Its mirror image in the x-axis is P of minus theta, its mirror image in the y-axis is P of 180 degrees minus theta, and its image under the half turn is P of 180 degrees plus theta. The coordinates of the four points differ only in their signs.")
def symmetry(a):
    frame(a, lim=1.35)
    a.polygon([p, images["180-T"], images["180+T"], images["-T"]], color="muted", dash="dotted")
    a.segment((0, 0), p, color="accent", width=1.2)
    a.segment(images["180-T"], images["-T"], color="muted", dash="dotted")
    a.point(p, "P(\\theta)", pos="above right", color="accent")
    a.point(images["180-T"], "P(180^\\circ - \\theta)", pos="above left")
    a.point(images["180+T"], "P(180^\\circ + \\theta)", pos="below left")
    a.point(images["-T"], "P(-\\theta)", pos="below right")
    a.angle((0, 0), (1, 0), p, r=16, color="accent")
    a.label(P(T / 2, 0.3), "\\theta", size="footnotesize", color="accent")
