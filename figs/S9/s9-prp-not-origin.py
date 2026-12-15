"""S9, Chapter 9, fig:prp-not-origin. Two relationships that are not proportional. (a) A taxi fare 5 + 2 d: a straight
line that starts at 5. (b) The area s times s of a square against its side: points on a curve."""

from mhb.figlib import FULL, figure
from s9kit_prp import graph_at


@figure("s9-prp-not-origin", size=(FULL, 2.4), panels=2, share=False, alt="Left: the taxi fare against the distance, points (0, 5) to (5, 15) on a straight line that meets the vertical axis at 5. Right: the area of a square against its side, points (0, 0), (1, 1), (2, 4), (3, 9), (4, 16) on a curve.")
def not_origin(a, b):
    P = graph_at(a, (0, 0), 5, 16, 1, 2, 0.85, 0.16, xname="distance (km)", yname="fare")
    pts = [P(d, 5 + 2 * d) for d in range(6)]
    a.curve([pts[0], pts[-1]], color="accent", width=1.0)
    for p in pts:
        a.point(p, color="accent", r=2.2)
    a.caption = "a start value"
    Q = graph_at(b, (0, 0), 4, 16, 1, 2, 1.05, 0.16, xname="side (cm)", yname="area (cm²)")
    b.curve([Q(s / 10, (s / 10) ** 2) for s in range(41)], color="accent", width=1.0)
    for s in range(5):
        b.point(Q(s, s * s), color="accent", r=2.2)
    b.caption = "a curve"
