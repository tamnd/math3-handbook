"""N20, Chapter 1, fig:hcov-besicovitch. Step 3 of the proof of the covering theorem of Besicovitch, in the plane.

Five earlier discs meet the new disc, which is scaled to the center 0 and the radius 1. The program checks every
inequality of the proof: the choice, the distances of the points y_i, and that the angle at 0 between two far centers
is not small.
"""

import math

from mhb.figlib import FULL, figure, tint

EARLIER = [(3.1, 20, 2.4), (3.0, 95, 2.2), (2.5, 160, 1.7), (1.9, 225, 1.3), (1.5, 290, 1.1)]   # |x|, angle, radius
X = [(d * math.cos(math.radians(a)), d * math.sin(math.radians(a))) for d, a, _ in EARLIER]
R = [r for _, _, r in EARLIER]
Y = [x if math.hypot(*x) <= 2 else (2 * x[0] / math.hypot(*x), 2 * x[1] / math.hypot(*x)) for x in X]
FAR = [i for i, x in enumerate(X) if math.hypot(*x) > 2]
assert FAR == [0, 1, 2]
for J, (XJ, RJ) in enumerate(zip(X, R)):
    assert RJ > 4 / 5 and RJ < math.hypot(*XJ) <= RJ + 1        # it meets the new disc and does not contain 0
    for I in range(J):
        assert math.dist(X[I], XJ) > R[I] and RJ < 1.25 * R[I]
        assert math.dist(Y[I], Y[J]) > 0.5
assert all(math.hypot(*y) > 4 / 5 for y in Y) and len(Y) < 81
assert all(math.isclose(math.hypot(*Y[i]), 2) for i in FAR)

ALT = ("(a) A shaded disc of radius 1 with five larger discs around it that meet it. The centers of the five discs "
       "are marked, and none of them lies in another disc or in the shaded disc. (b) The five centers without their "
       "discs, and a dashed circle of radius 2 around the shaded disc. Three centers are outside of the circle, and "
       "arrows along rays to the middle move them to the circle. The angle between two of the rays is marked.")


@figure("n20-hcov-besicovitch", size=(FULL * 0.95, 2.5), panels=2, share=False, aspect="equal", alt=ALT)
def draw(one, two):
    for c in (one, two):
        c.circle((0, 0), 1, color="ink", width=0.8, fill=tint("accent", 0.7), layer=0)
        c.point((0, 0), color="ink", r=1.5)
    for x, r in zip(X, R):
        one.circle(x, r, color="accent", width=0.9)
        one.point(x, color="ink", r=1.5)
    two.view(-3.3, 3.7, -2.35, 3.6)
    two.circle((0, 0), 2, color="muted", width=0.7, dash="dashed")
    for i, (x, y) in enumerate(zip(X, Y)):
        if i in FAR:
            two.segment((0, 0), y, color="muted", width=0.5)
            two.arrow(x, y, color="accent", width=0.9)
            two.point(x, color="ink", r=1.5)
            two.label(x, f"x_{i + 1}", pos=EARLIER[i][1])
        two.point(y, color="accent", r=2.0)
    two.label(Y[0], "y_1", pos=-25, color="accent", gap=5)
    two.label(Y[1], "y_2", pos=135, color="accent", gap=7)
    two.label(Y[2], "y_3", pos=235, color="accent", gap=4)
    two.label(Y[3], "y_4 = x_4", pos=215, color="accent", gap=9)
    two.label(Y[4], "y_5 = x_5", pos="left", color="accent", gap=4)
    two.angle((0, 0), X[0], X[1], r=14)
    two.label((0, 0), "0", pos="below", gap=3)
