"""N5, Chapter 6, fig:res-squares.

The squares C_1, C_2 and C_3 with the vertices (N + 1/2)(+-1 +- i), the poles of pi cot pi z at the integers, and the
poles +-i of 1/(z^2 + 1). On every square |cot pi z| <= coth(pi/2) = 1.090.

The method: the program samples |cot pi z| on the sides of C_1 to C_6 and checks the bound, and checks that the
maximum on the horizontal sides of C_1 is coth(3 pi/2), below the bound.
"""

import cmath
import math

from mhb.figlib import FULL, figure

def cot(z):
    return cmath.cos(z) / cmath.sin(z)


BOUND = 1 / math.tanh(math.pi / 2)
assert abs(BOUND - 1.090) < 5e-4
for N in range(1, 7):
    h = N + 0.5
    side = [complex(h * s, h * (2 * k / 400 - 1)) for s in (-1, 1) for k in range(401)]
    side += [complex(h * (2 * k / 400 - 1), h * s) for s in (-1, 1) for k in range(401)]
    assert max(abs(cot(math.pi * z)) for z in side) <= BOUND + 1e-12
top = max(abs(cot(math.pi * complex(1.5 * (2 * k / 400 - 1), 1.5))) for k in range(401))
assert abs(top - 1 / math.tanh(1.5 * math.pi)) < 1e-9

ALT = ("Three nested squares centred at 0 with half sides 1.5, 2.5 and 3.5, labelled C_1, C_2 and C_3. Points mark "
       "the integers from -3 to 3 on the real axis, between the squares, and the two points i and -i.")


@figure("n5-res-squares", size=(FULL * 0.55, 2.4), aspect="equal", alt=ALT)
def squares(c):
    c.view(-4.2, 4.6, -3.9, 4.1)
    c.axes(-4.0, 4.0, -3.8, 3.8, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[], yticks=[],
           zero="")
    for N in (1, 2, 3):
        h = N + 0.5
        sq = [(-h, -h), (h, -h), (h, h), (-h, h)]
        c.curve(sq + [sq[0]], color="accent", width=1.0)
        c.label((h, h), f"C_{N}", pos="above right", size="footnotesize", color="accent")
    for n in range(-3, 4):
        c.point((n, 0))
    c.point((0, 1), label="i", pos="right", hollow=True)
    c.point((0, -1), label="-i", pos="right", hollow=True)
