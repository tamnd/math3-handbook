"""G8, Chapter 8, fig:chad-preissmann.

The group of the octagon of g8chadkit.py. The side pairing a moves along the horizontal diameter c, and b is the side
pairing along the diameter in the direction 90 degrees. The isometry b takes c to the axis b(c) of b a b^{-1}, and the
points y, ay of c to the points by, bay of b(c). The octagon is drawn thin.

The program checks that b a b^{-1} moves the points of b(c) by the length of a, and other points by more.
"""

from g8chadkit import IN8, OCT, SIDE, Disc, arc, dist, glue
from mhb.figlib import FULL, figure

Y = [glue(0, 0j), 0j, glue(4, 0j)]
E = (glue(2, -1 + 0j), glue(2, 1 + 0j))


def conj(z):
    return glue(2, glue(0, glue(6, z)))


for z in (glue(2, 0j), glue(2, 0.3 + 0j)):
    assert abs(dist(z, conj(z)) - 2 * IN8) < 1e-7
assert dist(0j, conj(0j)) > 2 * IN8 + 1
print("displacement of 0 under b a b^-1", round(dist(0j, conj(0j)), 4), "of a", round(2 * IN8, 4))
ALT = ("A disc with a thin octagon in the middle, a horizontal diameter c, and a small arc at the top that is its image. A "
       "vertical arrow leads from the diameter to the arc.")


@figure("g8-chad-preissmann", size=(0.6 * FULL, 2.9), alt=ALT)
def picture(a):
    d = Disc(a)
    d.path([z for i in range(8) for z in arc(OCT[i], OCT[(i + 1) % 8], 20)], closed=True, color="muted", width=0.6)
    d.seg(-1 + 0j, 1 + 0j, color="series1", width=1.4)
    d.seg(*E, color="series2", width=1.4)
    top = SIDE[2]
    a.arrow((0, 0.05), (0, top.imag - 0.03), color="ink", width=0.9)
    d.label(0.45j, "b", pos="right", size="normalsize")
    d.dot(0j, "y", pos="below")
    d.dot(Y[0], "ay", pos="below left")
    d.dot(top, r=1.3)
    d.label(top, "by", pos="below right", gap=5)
    d.label(-0.5 + 0j, "c", pos="below", color="series1", size="normalsize")
    d.label(E[1], "b(c)", pos="above right", color="series2", size="normalsize")
