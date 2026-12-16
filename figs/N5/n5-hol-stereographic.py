"""N5, Chapter 1, fig:hol-stereographic.

A section of the unit sphere through the north pole N = (0, 0, 1) and the real axis. The line from N through the
point x of the real axis meets the sphere again at the point (2x, x^2 - 1)/(x^2 + 1) of the section. For x = 2 this is
(0.8, 0.6), in the upper half; for x = 1/2 it is (0.8, -0.6), in the lower half. Points outside the unit circle go to
the upper half sphere, points inside to the lower half, and the unit circle stays fixed.

The method: the program computes the two images, checks that they lie on the circle and on the lines through N.
"""

from mhb.figlib import FULL, figure


def image(x):
    return (2 * x / (x * x + 1), (x * x - 1) / (x * x + 1))


P2, PH = image(2.0), image(0.5)
assert abs(P2[0] - 0.8) < 1e-12 and abs(P2[1] - 0.6) < 1e-12
assert abs(PH[0] - 0.8) < 1e-12 and abs(PH[1] + 0.6) < 1e-12
for x, p in ((2.0, P2), (0.5, PH)):
    assert abs(p[0] ** 2 + p[1] ** 2 - 1) < 1e-12
    assert abs(p[0] * (-1) - x * (p[1] - 1)) < 1e-12   # p lies on the line through N = (0, 1) and (x, 0)
ALT = ("A circle of radius 1, the section of the sphere, and a horizontal line through its center, the plane. The "
       "top point N of the circle is marked. A line from N through the point 2 of the horizontal line meets the "
       "circle on its upper right part. A second line from N through the point 1/2 crosses the plane inside the "
       "circle and meets the circle on its lower right part.")


@figure("n5-hol-stereographic", size=(FULL * 0.55, 2.0), alt=ALT)
def stereo(c):
    c.view(-1.5, 2.6, -1.25, 1.3)
    c.circle((0, 0), 1.0, color="ink", width=0.8)
    c.segment((-1.45, 0), (2.5, 0), color="muted", width=0.6)
    c.segment((0, 1), (2, 0), color="accent", width=0.7)
    c.segment((0, 1), PH, color="accent", width=0.7, dash="dashed")
    c.point((0, 1), label="N", pos="above")
    c.point((0, 0), label="0", pos="below left")
    c.point((2, 0), label="2", pos="below")
    c.point((0.5, 0), label=r"\tfrac12", pos="below left")
    c.point(P2, color="accent", label="(0.8, 0.6)", pos="above right")
    c.point(PH, color="accent", label="(0.8, -0.6)", pos="right")
    c.label((2.5, 0), r"\mathbb{R}", pos="above")
