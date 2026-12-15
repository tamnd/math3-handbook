"""A3, Chapter 7, fig:sdp-plane-isometries. The isometry x -> Ax + b of the plane, as a rotation and then a translation.

A flag stands at the origin. The matrix A is the rotation by 90 degrees counterclockwise, and b = (3, 1). The rotation
turns the flag about the origin (dashed copy), and the translation then moves it by b (solid copy). The program applies
the maps to the corners of the flag.
"""

from mhb.figlib import figure

FLAG = [(0, 0), (0, 1.2), (0.8, 0.95), (0, 0.7)]
B = (3.0, 1.0)


def rot(p):
    return (-p[1], p[0])


TURNED = [rot(p) for p in FLAG]
MOVED = [(p[0] + B[0], p[1] + B[1]) for p in TURNED]
assert MOVED[1] == (1.8, 1.0)

ALT = ("A flag standing at the origin, the same flag turned a quarter turn counterclockwise about the origin and drawn "
       "dashed, so that it points left, and the turned flag moved by the vector b = (3, 1), drawn solid. An arrow for b "
       "runs from the origin to (3, 1).")


@figure("a3-sdp-plane-isometries", size=(3.6, 1.9), alt=ALT)
def iso(c):
    c.segment((-1.6, 0), (3.6, 0), color="light", width=0.4)
    c.segment((0, -0.4), (0, 1.6), color="light", width=0.4)
    for pts, col, dash in ((FLAG, "ink", "solid"), (TURNED, "muted", "dashed"), (MOVED, "series1", "solid")):
        c.segment(pts[0], pts[1], color=col, width=0.9, dash=dash)
        c.polygon(pts[1:], color=col, width=0.7, dash=dash)
    c.arrow((0, 0), B, color="series2", width=0.7, label="b", pos="below right", at=0.6)
    c.label((0.45, 1.25), "x", pos="right", size="footnotesize")
    c.label((-1.0, 0.95), "Ax", pos="above", size="footnotesize", color="muted")
    c.label((2.3, 1.75), "Ax + b", pos="above", size="footnotesize", color="series1")
