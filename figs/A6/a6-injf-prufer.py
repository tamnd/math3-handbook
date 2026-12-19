"""A6, Chapter 7, fig:injf-prufer. The Prüfer group Z(2^inf) on the circle R/Z.

The element x of Q/Z is drawn at the angle 360 x degrees. H_1, H_2 and H_3, the elements of order dividing 2, 4
and 8, sit on three circles of radius 1.0, 1.7 and 2.4, H_3 outside. The arrows, in the accent colour, are the steps
of doubling 3/8 -> 3/4 -> 1/2 -> 0; each goes from the angle of x to the angle of 2x and from the circle of x to the
next circle inside. The program checks the chain and the sizes of the H_k with fractions.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

R = {1: 1.0, 2: 1.7, 3: 2.4}
H = {k: [Fr(a, 2 ** k) for a in range(2 ** k)] for k in R}
assert [len(H[k]) for k in R] == [2, 4, 8]
for k in (2, 3):                                                         # doubling maps H_(k+1) onto H_k, two to one
    image = [(2 * x) % 1 for x in H[k]]
    assert sorted(set(image)) == H[k - 1] and all(image.count(y) == 2 for y in H[k - 1])
chain = [Fr(3, 8)]
while chain[-1] != 0:
    chain.append((2 * chain[-1]) % 1)
assert chain == [Fr(3, 8), Fr(3, 4), Fr(1, 2), Fr(0)]

ALT = ("Three circles around one centre, marked H 1, H 2 and H 3 from the inside out. The inner circle has two "
       "points, 0 and one half. The middle circle has four points at quarter turns, and the outer circle eight "
       "points at eighth turns, labelled 0, 1 over 8, up to 7 over 8. Curved arrows in the accent colour go from "
       "3 over 8 on the outer circle to 3 over 4 on the middle circle, then to one half and then to 0 on the "
       "inner circle.")


def pos(x, r):
    t = 2 * math.pi * float(x)
    return (r * math.cos(t), r * math.sin(t))


def spiral(c, x, r0, r1):
    a0, a1 = 360 * float(x), 360 * float(2 * x)
    if a1 <= a0:
        a1 += 360
    pts = []
    for i in range(41):
        s = i / 40
        t = math.radians(a0 + s * (a1 - a0))
        r = r0 + s * (r1 - r0)
        pts.append((r * math.cos(t), r * math.sin(t)))
    c.path(pts, color="accent", width=0.9, arrow="->")


def frac(x):
    return "0" if x == 0 else rf"\tfrac{{{x.numerator}}}{{{x.denominator}}}"


@figure("a6-injf-prufer", size=(FULL, 3.2), alt=ALT)
def prufer(c):
    for k, r in R.items():
        c.circle((0, 0), r, color="muted", width=0.6)
        for x in H[k]:
            c.point(pos(x, r), color="ink", r=1.6)
        c.label(pos(Fr(-1, 16) if k > 1 else Fr(-1, 10), r), f"H_{k}", pos="right", size="scriptsize",
                color="muted")
    for x in H[3]:
        c.label(pos(x, R[3]), frac(x), pos=math.degrees(2 * math.pi * float(x)), size="scriptsize")
    spiral(c, Fr(3, 8), R[3] - 0.08, R[2] + 0.08)
    spiral(c, Fr(3, 4), R[2] - 0.08, R[1] + 0.08)
    spiral(c, Fr(1, 2), R[1] - 0.08, 0.86)
    c.label(pos(Fr(3, 4), R[2]), r"\tfrac34", pos=135, size="scriptsize", color="accent")
    c.label(pos(Fr(1, 2), R[1]), r"\tfrac12", pos="right", size="scriptsize", color="accent")
    c.label(pos(0, R[1]), "0", pos=120, size="scriptsize", color="accent")
