"""A9, Chapter 5, fig:ssla-codim-one. A submodule W of codimension 1 and the kernel of the Casimir element.

W is drawn as a plane and X = ker c as a line. The program checks that cv is lambda times the projection of v onto W.
"""

from mhb.figlib import FULL, figure, tint

LAM = 1.0 / 0.6                                           # the factor from w to cw in the drawing
V, AXIS, CV = (0.894, 1.094), (0.28, 1.4), (1.15, 0.12)
T = (V[0] - CV[0] / LAM) / AXIS[0]                        # v = cv / lambda + t (0.28, 1.4)
assert abs(V[1] - CV[1] / LAM - T * AXIS[1]) < 0.01

ALT = ("A shaded parallelogram named W with a line named X = ker c through its origin that leaves the plane. In the plane "
       "an arrow w and a longer arrow cw = lambda w on the same line. A vector v outside the plane is joined by a thin "
       "arrow to the point cv in the plane.")


@figure("a9-ssla-codim-one", size=(FULL, 2.4), alt=ALT)
def codim_one(c):
    o = (0.0, 0.0)
    c.polygon([(-1.7, -0.5), (1.3, -0.5), (1.9, 0.5), (-1.1, 0.5)], fill=tint("accent", 0.85), color="accent", width=0.6)
    c.label((-1.25, -0.38), "W", pos="right", size="footnotesize", color="accent")
    c.segment((-0.12, -0.6), (-0.02, -0.1), color="muted", width=0.6, dash="dashed")
    c.segment(o, (0.28, 1.4), color="ink", width=1.2)
    c.label((0.28, 1.4), r"X = \ker c", pos="left", size="footnotesize")
    c.arrow(o, (-0.6, 0.15), color="ink", width=0.9)
    c.label((-0.55, 0.14), "w", pos="below", size="footnotesize")
    c.arrow((-0.6, 0.15), (-1.0, 0.25), color="accent", width=0.9)
    c.label((-0.98, 0.25), r"cw = \lambda w", pos="above", size="footnotesize")
    c.arrow(o, (0.894, 1.094), color="ink", width=0.9)
    c.label((0.894, 1.094), "v", pos="right", size="footnotesize")
    c.arrow(o, (1.15, 0.12), color="accent", width=0.9)
    c.label((1.15, 0.1), r"cv \in W", pos="below", size="footnotesize")
    c.arrow((0.92, 1.0), (1.13, 0.2), color="muted", width=0.6)
    c.label((1.07, 0.65), "c", pos="right", size="footnotesize")
    c.point(o, color="ink")
