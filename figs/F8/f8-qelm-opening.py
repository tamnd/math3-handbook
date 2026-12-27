"""F8 Chapter 4, fig:qelm-opening. The surface x^2 + bx + c = 0 over the real numbers and its shadow.

The surface is c = -x^2 - bx, and the program draws the part with |b| <= 2 and c >= -2. It checks that the sample
points satisfy the equation, that the two solutions meet on the fold c = b^2/4, x = -b/2, and that a point (b, c) is in
the shadow if and only if b^2 >= 4c. The height x is scaled by the factor H.
"""

from math import sqrt

from mhb.figlib import FULL, Camera, figure, tint

B, LOW, H, FLOOR = 2.0, -2.0, 0.72, -5.1
CAM = Camera(azimuth=24.0, elevation=24.0)
NB, NX = 16, 24


def roots(b, c):
    """The real solutions x of x^2 + bx + c = 0."""
    d = b * b - 4 * c
    return [] if d < 0 else [(-b - sqrt(d)) / 2, (-b + sqrt(d)) / 2]


def on(b, s):
    """The point of the surface over b with the parameter s in [-1, 1]: the fold is s = 0, the border c = LOW is s = 1, -1."""
    x = -b / 2 + s * sqrt(b * b - 4 * LOW) / 2
    return b, -x * x - b * x, x


def P(b, c, x):
    return CAM.project((b, c, H * x))


GB = [-B + 2 * B * i / NB for i in range(NB + 1)]
GS = [-1 + 2 * j / NX for j in range(NX + 1)]
for b0 in GB:
    assert max(abs(x - b0 * 0 - y) for x, y in zip(roots(b0, b0 * b0 / 4), [-b0 / 2] * 2)) < 1e-12
    assert abs(on(b0, 0)[1] - b0 * b0 / 4) < 1e-12 and abs(on(b0, 1)[1] - LOW) < 1e-12 and abs(on(b0, -1)[1] - LOW) < 1e-12
    for s0 in GS:
        b1, c1, x1 = on(b0, s0)
        assert abs(x1 * x1 + b1 * x1 + c1) < 1e-12 and LOW - 1e-12 <= c1 <= b1 * b1 / 4 + 1e-12
assert all(bool(roots(i / 4, j / 4)) == ((i / 4) ** 2 >= j) for i in range(-8, 9) for j in range(-8, 9))
assert roots(0, -1) == [-1, 1]

ALT = ("A curved sheet like a tunnel lies over a flat rectangle, the plane of b and c. The sheet has an upper and a "
       "lower half that meet in a fold on the right. The part of the rectangle under the sheet is shaded, and it "
       "ends at the curve b^2 = 4c under the fold. A dashed vertical line over one point of the shaded part meets "
       "the sheet twice.")


@figure("f8-qelm-opening", size=(FULL * 0.9, 3.0), alt=ALT)
def opening(c):
    def F(b, k):
        return P(b, k, FLOOR)

    c.polygon([F(-B, LOW), F(B, LOW), F(B, 1.6), F(-B, 1.6)], color="muted", width=0.5)
    edge = [F(b, b * b / 4) for b in GB]
    shade = tint("accent", 0.72)
    c.polygon([F(-B, LOW), *edge, F(B, LOW)], fill=shade, color=shade, width=0.1)
    c.curve(edge, width=1.3)
    quads = []
    for i in range(NB):
        for j in range(NX):
            corner = [on(GB[i], GS[j]), on(GB[i + 1], GS[j]), on(GB[i + 1], GS[j + 1]), on(GB[i], GS[j + 1])]
            mid = [sum(q[k] for q in corner) / 4 for k in range(3)]
            quads.append((CAM.depth((mid[0], mid[1], H * mid[2])), i, j, [P(*q) for q in corner]))
    for _, i, j, q in sorted(quads, key=lambda t: t[0]):
        pale = tint("accent", 0.9 if j >= NX // 2 else 0.8)
        c.polygon(q, fill=pale, color=pale, width=0.2)
        if i % 4 == 0:
            c.segment(q[0], q[3], color="muted", width=0.3)
        if i == NB - 1:
            c.segment(q[1], q[2], color="ink", width=0.8)
        if j == 0 or j == NX - 1:
            c.segment(*((q[0], q[1]) if j == 0 else (q[3], q[2])), color="ink", width=0.8)
    c.curve([P(*on(b, 0)) for b in GB], width=1.3)
    for b in (-B, B):
        c.helper(P(*on(b, 0)), F(b, b * b / 4))
    c.helper(P(B, -1, roots(B, -1)[0]), F(B, -1))
    for x in roots(B, -1):
        c.point(P(B, -1, x), r=1.8)
    c.segment(P(B, -1, roots(B, -1)[0]), P(B, -1, roots(B, -1)[1]), color="muted", width=0.5, dash="dashed")
    c.point(F(B, -1), r=1.8)
    c.label(F(0.2, 0.0), "b^2 = 4c", pos="right", size="small", gap=5, color="accent")
    c.text(F(0.3, -1.15), "the shadow", size="small", color="accent")
    c.text(P(*on(0.0, 0)), "the fold", pos="right", size="small", gap=6, color="accent")
    c.text(P(*on(B, 0.75)), "the surface", pos="above left", size="small", gap=6)
    p, q = F(B * 1.12, LOW), F(B * 1.12, LOW + 1.1)
    c.arrow(p, q, width=0.6)
    c.label(q, "c", pos="right", size="small", gap=2)
    p, q = F(B, LOW * 1.12), F(B - 1.6, LOW * 1.12)
    c.arrow(q, p, width=0.6)
    c.label(q, "b", pos="above", size="small", gap=2)
