"""N6, Chapter 11, fig:cvar-elementary. The three kinds of elementary maps acting on a unit square.

(a) The swap E(x, y) = (y, x) of the two coordinates, |det| = 1. (b) The scaling E(x, y) = (2x, y) of one
coordinate, |det| = 2. (c) The shear E(x, y) = (x, y + x), which adds the first coordinate to the second, det = 1.
The square [1, 2] x [0.25, 1.25] is dashed, its image is shaded, and the arrow is the image of its lower edge, from
(1, 0.25) to (2, 0.25), which shows how the square is turned.

The program checks the three determinants against the shoelace areas of the images.
"""

from mhb.figlib import FULL, figure


def shoelace(p):
    return abs(sum(p[i][0] * p[i - 1][1] - p[i - 1][0] * p[i][1] for i in range(len(p)))) / 2


SQ = [(1, 0.25), (2, 0.25), (2, 1.25), (1, 1.25)]
MAPS = [(lambda x, y: (y, x), r"swap, $|\det| = 1$", 1),
        (lambda x, y: (2 * x, y), r"scaling, $|\det| = 2$", 2),
        (lambda x, y: (x, y + x), r"shear, $|\det| = 1$", 1)]
for f, _, d in MAPS:
    assert abs(shoelace([f(*p) for p in SQ]) - d) < 1e-12

ALT = ("Three panels, each with a unit square dashed and its image shaded, with an arrow for the image of its "
       "lower edge. (a) The swap of x and y: the square is reflected in the diagonal, and the arrow points up. (b) "
       "The scaling of x by 2: a rectangle 2 wide. (c) The shear that adds x to y: a parallelogram that leans up.")


@figure("n6-cvar-elementary", size=(FULL, 1.75), panels=3, share=True, alt=ALT)
def elementary(*cs):
    for c, (f, cap, _) in zip(cs, MAPS):
        c.axes(0, 4.1, 0, 3.4, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4], yticks=[1, 2, 3], over=0.2)
        img = [f(*p) for p in SQ]
        c.region(img, color="accent", k=0.5, edge="accent")
        c.polygon(SQ, color="ink", width=0.7, dash="dashed")
        c.arrow(f(1, 0.25), f(2, 0.25), color="ink", width=1.2)
        c.caption = cap
