"""N5, Chapter 6, fig:res-opening.

The closed curve [-R, R] followed by the upper half of C(0, R), with R = 2, and the four poles of 1/(1 + z^4). The
poles e^{i pi/4} and e^{3 i pi/4} lie inside, with the residues -e^{i pi/4}/4 and -e^{3 i pi/4}/4, and 2 pi i times
their sum is pi/sqrt 2 = 2.2214, the integral of 1/(1 + x^4) over the line.

The method: the program finds the poles, computes each residue as 1/(4a^3), checks the two inside, and compares
2 pi i times the sum with a midpoint sum of 1/(1 + x^4) over [-200, 200] plus the two tails.
"""

import cmath
import math

from mhb.figlib import FULL, figure

R = 2.0
POLES = [cmath.exp(1j * math.pi * (2 * k + 1) / 4) for k in range(4)]
RES = [1 / (4 * a ** 3) for a in POLES]
for a, r in zip(POLES, RES):
    assert abs(r + a / 4) < 1e-12
INSIDE = [k for k, a in enumerate(POLES) if a.imag > 0]
assert INSIDE == [0, 1]
VALUE = 2j * math.pi * (RES[0] + RES[1])
assert abs(VALUE - math.pi / math.sqrt(2)) < 1e-12 and abs(VALUE.real - 2.2214) < 5e-5
N, L = 400000, 200.0
h = 2 * L / N
quad = sum(1 / (1 + (-L + (k + 0.5) * h) ** 4) for k in range(N)) * h + 2 / (3 * L ** 3)
assert abs(quad - VALUE.real) < 1e-8

ALT = ("A half disc of radius 2 above the real axis, shaded, with its boundary run counterclockwise: the segment from "
       "-2 to 2 and the upper half circle. Four points on the unit circle at angles 45, 135, 225 and 315 degrees; "
       "the two upper ones lie in the half disc.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-res-opening", size=(FULL * 0.6, 1.9), aspect="equal", alt=ALT)
def opening(c):
    c.view(-2.6, 2.7, -1.15, 2.35)
    halo_axes(c, -2.4, 2.4, -1.0, 2.2, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-2, -1, 1, 2],
           yticks=[1, 2], zero="0")
    arc = [(R * math.cos(math.pi * k / 120), R * math.sin(math.pi * k / 120)) for k in range(121)]
    c.region(arc + [(-R, 0)], color="accent", k=0.85)
    c.curve(arc + [(-R, 0), (R, 0)], color="accent")
    c.arrow((0.2, 0), (0.6, 0), color="accent")
    c.arrow((R * math.cos(0.6), R * math.sin(0.6)), (R * math.cos(0.75), R * math.sin(0.75)), color="accent")
    for k, a in enumerate(POLES):
        c.point((a.real, a.imag), label=(r"e^{i\pi/4}", r"e^{3i\pi/4}")[k] if k < 2 else None,
                pos="right" if k == 0 else "left", hollow=k >= 2)
    c.label((-1.5, 1.6), "S_R", pos="left", size="footnotesize")
