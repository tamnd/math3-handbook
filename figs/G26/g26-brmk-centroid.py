"""G26, Chapter 5, fig:brmk-centroid. The cone of the proof of thm:brmk-grunbaum in the plane.

K is a pentagon, moved so that its centroid is 0, and u = e2, so the height is s = y and the section length is the
chord length v(s) = r(s). With rho = r(0), gamma = 2 V_+ / rho and g(s) = rho (1 - s / gamma), the triangle with the
chords g(s) on [a', gamma] has the same area V_+ as K above 0 and the same area V_- below. The program checks this,
checks r <= g below 0, checks that the centroid height m of the triangle is >= 0, and checks that the part of the
triangle above m is 4/9 of its area.
"""

import math

from mhb.figlib import FULL, figure

RAW = [(-1.3, -0.9), (0.9, -1.1), (1.7, 0.1), (0.7, 1.5), (-0.8, 1.0)]


def poly_area(pts):
    return 0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))


def poly_centroid(pts):
    a = poly_area(pts)
    cx = sum((p[0] + q[0]) * (p[0] * q[1] - q[0] * p[1]) for p, q in zip(pts, pts[1:] + pts[:1])) / (6 * a)
    cy = sum((p[1] + q[1]) * (p[0] * q[1] - q[0] * p[1]) for p, q in zip(pts, pts[1:] + pts[:1])) / (6 * a)
    return cx, cy


C0 = poly_centroid(RAW)
K = [(x - C0[0], y - C0[1]) for x, y in RAW]
assert poly_area(K) > 0


def clip_above(pts, h, keep_above=True):
    """The part of the polygon with y >= h (or y <= h)."""
    sign = 1 if keep_above else -1
    out = []
    for p, q in zip(pts, pts[1:] + pts[:1]):
        fp, fq = sign * (p[1] - h), sign * (q[1] - h)
        if fp >= 0:
            out.append(p)
        if fp * fq < 0:
            t = fp / (fp - fq)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def chord(pts, h):
    xs = []
    for p, q in zip(pts, pts[1:] + pts[:1]):
        if (p[1] - h) * (q[1] - h) <= 0 and p[1] != q[1]:
            t = (h - p[1]) / (q[1] - p[1])
            xs.append(p[0] + t * (q[0] - p[0]))
    return (min(xs), max(xs)) if xs else None


V = poly_area(K)
KP, KM = clip_above(K, 0.0), clip_above(K, 0.0, keep_above=False)
VP, VM = poly_area(KP), poly_area(KM)
assert math.isclose(VP + VM, V)
x0, x1 = chord(K, 0.0)
RHO = x1 - x0
GAMMA = 2 * VP / RHO


def g(s):
    return RHO * (1 - s / GAMMA)


# a' solves the integral of g from a' to 0 equal to V_-: rho (-a') + rho a'^2 / (2 gamma) = V_-.
AP = -GAMMA * (math.sqrt(1 + 2 * VM / (RHO * GAMMA)) - 1)
assert math.isclose(RHO * (-AP) + RHO * AP * AP / (2 * GAMMA), VM)
A = min(y for _, y in K)
assert AP >= A
for k in range(1, 200):
    s = A * k / 200
    lo, hi = chord(K, s)
    assert hi - lo <= g(s) + 1e-12
ETA = GAMMA - AP
M = AP + ETA / 3
assert M >= 0
ABOVE = (g(M) * (GAMMA - M)) / 2
assert math.isclose(ABOVE, 4 / 9 * V)


def tri(lo, hi):
    """The part of the triangle between the heights lo and hi, with the chords centred on x = 0."""
    return [(-g(lo) / 2, lo), (g(lo) / 2, lo), (g(hi) / 2, hi), (-g(hi) / 2, hi)]


ALT = ("Two panels. Left: a convex pentagon K with its centroid marked at the origin and a horizontal dashed line "
       "through it; the part above the line is shaded in one colour and the part below in another. Right: a triangle "
       "with its apex at the top, shaded in the same way above and below the same horizontal line, so that the two "
       "parts have the areas of the two parts of K; a second dashed line a little higher passes through the centroid "
       "of the triangle at the height m.")


@figure("g26-brmk-centroid", size=(FULL, 2.6), panels=2, cols=2, alt=ALT)
def centroidfig(a, b):
    a.view(-2.0, 2.2, -1.6, 2.4)
    a.region(KP, color="accent", edge="ink")
    a.region(KM, color="muted", edge="ink")
    a.segment((-1.9, 0.0), (2.1, 0.0), dash="dashed")
    a.point((0.0, 0.0), r=1.8)
    a.label((0.0, 0.0), "0", pos="below right")
    a.label((2.1, 0.0), "s = 0", pos="above left", size="footnotesize")
    a.label((0.1, 0.8), "K", pos="center")
    b.view(-2.0, 2.2, -1.6, 2.4)
    b.region(tri(0.0, GAMMA), color="accent", edge="ink")
    b.region(tri(AP, 0.0), color="muted", edge="ink")
    b.segment((-1.9, 0.0), (2.1, 0.0), dash="dashed")
    b.segment((-1.9, M), (2.1, M), dash="dotted")
    b.label((2.1, 0.0), "s = 0", pos="below left", size="footnotesize")
    b.label((2.1, M), "s = m", pos="above left", size="footnotesize")
    b.point((0.0, M), r=1.8)
    b.label((0.0, GAMMA), r"s = \gamma", pos="right", size="footnotesize")
    b.label((g(AP) / 2, AP), r"s = a'", pos="right", size="footnotesize")
