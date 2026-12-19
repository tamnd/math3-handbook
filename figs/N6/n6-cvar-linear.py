"""N6, Chapter 11, fig:cvar-linear. The unit square and its images under a shear and a scaling.

Left: the shear S(x, y) = (x + y, y), with det S = 1. The image of [0, 1]^2 is the parallelogram with the corners
(0, 0), (1, 0), (2, 1), (1, 1); each horizontal section has length 1, so its area is 1. Right: the scaling
D(x, y) = (2x, 1.5y), with det D = 3; the image is the rectangle [0, 2] x [0, 1.5] of area 3.

The program computes both areas with the shoelace formula and compares them with |det|.
"""

from mhb.figlib import FULL, figure


def shoelace(p):
    return abs(sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))) / 2


SQ = [(0, 0), (1, 0), (1, 1), (0, 1)]
SH = [(x + y, y) for x, y in SQ]
SC = [(2 * x, 1.5 * y) for x, y in SQ]
assert shoelace(SQ) == 1 and abs(shoelace(SH) - 1) < 1e-12 and abs(shoelace(SC) - 3) < 1e-12
assert SH[2] == (2, 1) and SC[2] == (2, 1.5)
LAB = {"1": (1.45, 0.82), "3": (1.5, 1.25)}
# Each label centre is at least 0.35 to the right of the dashed edge x = 1 and inside its image.
assert all(x - 1 >= 0.35 for x, _ in LAB.values())
assert LAB["1"][1] < LAB["1"][0] < LAB["1"][1] + 1 and LAB["3"][1] > 1.1

ALT = ("Two panels, each with the unit square drawn in outline. Left: its image under a shear, a parallelogram "
       "leaning to the right with corners (0, 0), (1, 0), (2, 1) and (1, 1), area 1. Right: its image under a "
       "scaling, a rectangle 2 wide and 1.5 high, area 3.")


@figure("n6-cvar-linear", size=(FULL, 1.8), panels=2, share=True, alt=ALT)
def linear(a, b):
    for c, img, cap, lab in ((a, SH, r"shear $S$, $\det S = 1$", "1"), (b, SC, r"scaling $D$, $\det D = 3$", "3")):
        c.axes(0, 2.2, 0, 1.6, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[1], over=0.2)
        c.region(img, color="accent", k=0.5, edge="accent")
        c.polygon(SQ, color="ink", width=0.7, dash="dashed")
        # The label sits inside the image and to the right of the dashed line x = 1.
        c.label(LAB[lab], r"\text{area } " + lab, pos="center")
        c.caption = cap
