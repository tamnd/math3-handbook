"""C13, Chapter 2, fig:rvgn-ratio. The region C_h = {0 < u <= sqrt(h(v/u))} for h(x) = exp(-x^2/2), bounded by the
curves v = +-2 u sqrt(-log u), inside the rectangle (0, 1] x [-b, b] with b = sqrt(2/e), and the rays v/u = x for
x = +-1, +-2, drawn from the origin to the boundary point u = exp(-x^2/4). Checked: b = 0.8577638850; the area of
C_h by the midpoint rule with 200000 steps is 1.2533141 (half the integral of h), and its share of the rectangle is
0.7306; the largest |v| on the boundary is b, at u = exp(-1/2)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

import math  # noqa: E402

B = math.sqrt(2 / math.e)


def edge(u):
    return 2 * u * math.sqrt(-math.log(u)) if 0 < u < 1 else 0.0


n = 200000
AREA = sum(2 * edge((i + 0.5) / n) for i in range(n)) / n
SHARE = AREA / (2 * B)
assert abs(B - 0.8577638850) < 1e-10
assert abs(AREA - math.sqrt(2 * math.pi) / 2) < 1e-6 and abs(AREA - 1.2533141) < 1e-6
assert abs(SHARE - 0.7306) < 5e-5
assert abs(edge(math.exp(-0.5)) - B) < 1e-12
US = [i / 400 for i in range(401)]
UPPER = [(u, edge(u)) for u in US]
LOWER = [(u, -edge(u)) for u in US]

ALT = ("A region in the (u, v) plane shaped like a rounded drop that opens to the right, from the origin to "
       "u = 1, symmetric about the u axis, with the largest height 0.86 near u = 0.61. It sits in a rectangle from "
       "u = 0 to 1 and v = -0.86 to 0.86. Four rays from the origin, with slopes 1, -1, 2 and -2, end on the "
       "boundary of the region.")


@figure("c13-rvgn-ratio-region", size=(2.6, 2.8), aspect="equal", alt=ALT)
def draw(c):
    c.region(UPPER + LOWER[::-1], color="accent", k=0.7)
    c.polygon([(0, -B), (1, -B), (1, B), (0, B)], color="muted", width=style.CTRL, dash="dashed")
    c.axes(0, 1.0, -1.0, 1.0, xlabel="u", ylabel="v", xticks=[0.5], yticks=[-B, B],
           yticklabels=[r"-\sqrt{2/e}", r"\sqrt{2/e}"], origin=(0, 0), over=0.12, zero="")
    c.curve(UPPER, color="accent", width=style.CURVE)
    c.curve(LOWER, color="accent", width=style.CURVE)
    for x in (1, -1, 2, -2):
        u = math.exp(-x * x / 4)
        c.segment((0, 0), (u, x * u), color="ink", width=style.CTRL)
        ang = (45 if abs(x) == 1 else 150) * (1 if x > 0 else -1)  # outward, past the end of the ray
        c.label((u, x * u), f"x = {x}", pos=ang, size="scriptsize", halo=True)
