"""F8 Chapter 4, fig:qelm-opening. The surface x^2 + bx + c = 0 over the real numbers and its shadow.

The surface is c = -x^2 - bx, and the program draws the part with |b| <= 2 and c >= -2. It checks that the sample
points satisfy the equation, that the two solutions meet on the fold c = b^2/4, x = -b/2, and that a point (b, c) is in
the shadow if and only if b^2 >= 4c. The height x is scaled by the factor H
and the direction of c by the factor WIDE. The dashed line stands over the point (b, c) = (B, AT).
"""

from math import sqrt

from mhb.figlib import FULL, Camera, figure, tint

B, LOW, H, FLOOR = 2.0, -2.0, 0.56, -5.8
WIDE, AT = 1.55, -1.5
CAM = Camera(azimuth=24.0, elevation=24.0)
NB, NX = 16, 24


def roots(b, c):
    """The real solutions x of x^2 + bx + c = 0."""
    d = b * b - 4 * c
    return [] if d < 0 else [(-b - sqrt(d)) / 2, (-b + sqrt(d)) / 2]


def on(b, s):
    """The point of the surface over b with s in [-1, 1]. The fold is s = 0, and c = LOW is s = 1, -1."""
    x = -b / 2 + s * sqrt(b * b - 4 * LOW) / 2
    return b, -x * x - b * x, x


def P(b, c, x):
    return CAM.project((b, WIDE * c, H * x))


GB = [-B + 2 * B * i / NB for i in range(NB + 1)]
GS = [-1 + 2 * j / NX for j in range(NX + 1)]
for b0 in GB:
    assert all(abs(x + b0 / 2) < 1e-12 for x in roots(b0, b0 * b0 / 4))
    assert abs(on(b0, 0)[1] - b0 * b0 / 4) < 1e-12 and all(abs(on(b0, s)[1] - LOW) < 1e-12 for s in (-1, 1))
    for s0 in GS:
        b1, c1, x1 = on(b0, s0)
        assert abs(x1 * x1 + b1 * x1 + c1) < 1e-12 and LOW - 1e-12 <= c1 <= b1 * b1 / 4 + 1e-12
assert all(bool(roots(i / 4, j / 4)) == ((i / 4) ** 2 >= j) for i in range(-8, 9) for j in range(-8, 9))
assert len(roots(B, AT)) == 2

ALT = ("A curved sheet like a tunnel lies over a flat rectangle, the plane of b and c. The sheet has an upper and a "
       "lower half that meet in a fold on the right. The part of the rectangle under the sheet is shaded, and it "
       "ends at the curve b^2 = 4c under the fold. A dashed vertical line over one point of the shaded part meets "
       "the sheet twice.")


@figure("f8-qelm-opening", size=(FULL * 0.68, 3.1), alt=ALT)
def opening(c):
    def F(b, k):
        return P(b, k, FLOOR)

    c.polygon([F(-B, LOW), F(B, LOW), F(B, 1.6), F(-B, 1.6)], color="muted", width=0.5)
    edge = [F(b, b * b / 4) for b in GB]
    shade = tint("accent", 0.72)
    c.polygon([F(-B, LOW), *edge, F(B, LOW)], fill=shade, color=shade, width=0.1)
    c.curve(edge, width=1.3)
    # First the lower half of the sheet, then the upper half, which lies above it. In each half all patches are filled
    # before the lines are drawn, each line as one path.
    for js, light in ((range(NX // 2), 0.8), (range(NX // 2, NX), 0.9)):
        pale = tint("accent", light)
        for i in range(NB):
            for j in js:
                corner = [on(GB[i], GS[j]), on(GB[i + 1], GS[j]), on(GB[i + 1], GS[j + 1]), on(GB[i], GS[j + 1])]
                c.polygon([P(*q) for q in corner], fill=pale, color=pale, width=0.2)
        part = [GS[j] for j in (*js, js[-1] + 1)]
        for i in range(0, NB, 4):
            c.curve([P(*on(GB[i], s)) for s in part], color="muted", width=0.3)
        c.curve([P(*on(B, s)) for s in part], color="ink", width=0.8)
        end = part[0] if part[0] == -1 else part[-1]
        c.curve([P(*on(b, end)) for b in GB], color="ink", width=0.8)
    c.curve([P(*on(b, 0)) for b in GB], width=1.3)
    for b in (-B, B):
        c.helper(P(*on(b, 0)), F(b, b * b / 4))
    c.helper(P(B, AT, roots(B, AT)[0]), F(B, AT))
    for x in roots(B, AT):
        c.point(P(B, AT, x), r=1.8)
    c.segment(P(B, AT, roots(B, AT)[0]), P(B, AT, roots(B, AT)[1]), color="muted", width=0.5, dash="dashed")
    c.point(F(B, AT), r=1.8)
    c.label(F(-0.1, 0.98), "b^2 = 4c", pos="center", size="small", color="accent")
    c.text(F(0.1, -0.85), "the shadow", size="small", color="accent")
    c.text(P(*on(0.0, 0)), "the fold", pos="right", size="small", gap=6, color="accent")
    c.text(P(*on(0.4, 1)), "the surface", pos="left", size="small", gap=6)
    p, q = F(B * 1.22, LOW), F(B * 1.22, LOW + 0.9)
    c.arrow(p, q, width=0.6)
    c.label(q, "c", pos="below", size="small", gap=3)
    p, q = F(B, LOW * 1.1), F(B - 1.6, LOW * 1.1)
    c.arrow(q, p, width=0.6)
    c.label(q, "b", pos="above", size="small", gap=2)
