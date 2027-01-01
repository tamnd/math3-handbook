"""C13, Chapter 8, fig:drmc-two-cases. The two cases of the proof of Harris's theorem for the AR(1) chain with
V(x) = 1 + x^2 and R = 7: case A is the region V(x) + V(y) >= 7 outside the circle x^2 + y^2 = 5, case B is the
disc inside it, which lies in the square C x C with C = [-sqrt 6, sqrt 6]. Checked: the circle has the radius
sqrt(R - 2) = sqrt 5; a point of the disc has |x| <= sqrt 5 < sqrt 6, so V(x) <= 6 = R - 1 and the disc lies in the
square; the corner (sqrt 6, sqrt 6) is in case A."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import math  # noqa: E402

R = 7.0
RAD = math.sqrt(R - 2)
C = math.sqrt(R - 1)
L = 3.2
assert abs(RAD - math.sqrt(5)) < 1e-12 and RAD < C
assert 1 + RAD ** 2 <= R - 1 + 1e-12
assert 2 * (1 + C * C) >= R

ALT = ("A square plot from minus 3.2 to 3.2 in x and y. A circle of radius about 2.24 is centred at the origin. The "
       "region outside the circle is shaded and marked A. The disc inside is white and marked B. A dashed square with "
       "corners at plus and minus 2.45 contains the disc and touches nothing else; its corners stick out into A.")


@figure("c13-drmc-two-cases", size=(3.2, 3.0), aspect="equal", alt=ALT)
def draw(cv):
    n = 144
    ring = [(RAD * math.cos(2 * math.pi * k / n), -RAD * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]
    box = [(L, 0), (L, L), (-L, L), (-L, -L), (L, -L), (L, 0)]
    cv.region(box + [(RAD, 0)] + ring + [(RAD, 0)], color="series1")
    cv.axes(-L, L, -L, L, xlabel="x", ylabel="y", xticks=[-C, 0, C], yticks=[-C, C],
            xticklabels=[r"-\sqrt 6", "", r"\sqrt 6"], yticklabels=[r"-\sqrt 6", r"\sqrt 6"], over=0.3, zero="")
    cv.circle((0, 0), RAD, color="series1", width=style.VECTOR)
    cv.polygon([(-C, -C), (C, -C), (C, C), (-C, C)], color="ink", width=style.CTRL, dash="dashed")
    cv.text((2.75, 2.75), "A", size="small")
    cv.text((-1.0, 1.0), "B", size="small")
    cv.label((C, -C), r"C \times C", pos="below right", size="footnotesize")
