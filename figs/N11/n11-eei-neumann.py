"""N11, Chapter 8, fig:eei-neumann. A thin rectangle in the unit square and the Neumann eigenvalues of both."""

import math

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

L, H = 1.3, 0.1
S = math.sqrt(0.5)


def turn(s, t):
    """The point of the rectangle with the coordinates s along and t across its axis."""
    return 0.5 + S * (s - t), 0.5 + S * (s + t)


CORNERS = [turn(a * L / 2, b * H / 2) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
assert all(0 < x < 1 and 0 < y < 1 for x, y in CORNERS)


def list_of(l, h):
    return sorted(math.pi ** 2 * (j * j / l ** 2 + k * k / h ** 2) for j in range(8) for k in range(8))[:5]


SQUARE, THIN = list_of(1, 1), list_of(L, H)
assert abs(SQUARE[1] - 9.870) < 1e-3 and abs(THIN[1] - 5.840) < 1e-3 and THIN[1] < SQUARE[1]

ALT = ("(a) A square with a thin rectangle along its diagonal. Seven short lines cross the rectangle. (b) Dots and "
       "rings for the places 1 to 5. At place 1 both are 0. At place 2 the ring is below the dot. From place 3 on the "
       "rings are above the dots.")


@figure("n11-eei-neumann", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", ratios=(1, 1.4), alt=ALT)
def draw(one, two):
    one.aspect = "equal"
    one.polygon([(0, 0), (1, 0), (1, 1), (0, 1)], color="ink", width=1.0)
    one.polygon(CORNERS, fill=tint("accent", 0.85), color="accent", width=1.1)
    for i in range(1, 8):
        s = L * (math.acos(1 - i / 4) / math.pi - 0.5)
        one.segment(turn(s, -H / 2), turn(s, H / 2), color="accent", width=1.0)
    two.axes(0, 5, 0, 100, xlabel="k", ylabel=r"\mu_k", xticks=[1, 2, 3, 4, 5], yticks=[20, 40, 60, 80, 100], over=0.4)
    for k in range(5):
        two.point((k + 1, THIN[k]), color="accent", hollow=True, r=3.0)
        two.point((k + 1, SQUARE[k]), color="ink", r=1.7)
