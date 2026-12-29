"""G26, Chapter 5, fig:brmk-match. Sections that cut off the same part of the area, for the proof of thm:brmk-equality.

K is a triangle and L a pentagon of the same area. For tau = 1/4, 1/2, 3/4 the program finds the heights k(tau) and
l(tau) below which K and L hold the part tau of their area. In M = (K + L)/2 it draws the line at the height
m(tau) = (k(tau) + l(tau))/2 and on it the chord (K(k) + L(l))/2, and it checks that this chord lies in the chord
of M at that height, as the proof uses.
"""

import math

from mhb.figlib import FULL, figure

K0 = [(0.0, 0.0), (2.0, 0.0), (0.5, 1.9)]
L0 = [(0.0, 0.3), (1.0, -0.2), (1.8, 0.6), (1.3, 1.4), (0.2, 1.2)]
TAUS = (0.25, 0.5, 0.75)


def area(pts):
    return 0.5 * sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(pts, pts[1:] + pts[:1]))


def scaled(pts, f, dx):
    return [(f * x + dx, f * y) for x, y in pts]


L0 = scaled(L0, math.sqrt(area(K0) / area(L0)), 0.0)
assert math.isclose(area(K0), area(L0))


def hull(pts):
    pts = sorted(set(pts))

    def half(seq):
        out = []
        for p in seq:
            while len(out) >= 2 and ((out[-1][0] - out[-2][0]) * (p[1] - out[-2][1])
                                     - (out[-1][1] - out[-2][1]) * (p[0] - out[-2][0])) <= 0:
                out.pop()
            out.append(p)
        return out

    lo, hi = half(pts), half(pts[::-1])
    return lo[:-1] + hi[:-1]


def below(pts, h):
    out = []
    for p, q in zip(pts, pts[1:] + pts[:1]):
        if p[1] <= h:
            out.append(p)
        if (p[1] - h) * (q[1] - h) < 0:
            t = (h - p[1]) / (q[1] - p[1])
            out.append((p[0] + t * (q[0] - p[0]), h))
    return out


def chord(pts, h):
    xs = []
    for p, q in zip(pts, pts[1:] + pts[:1]):
        if (p[1] - h) * (q[1] - h) <= 0 and p[1] != q[1]:
            t = (h - p[1]) / (q[1] - p[1])
            xs.append(p[0] + t * (q[0] - p[0]))
    return min(xs), max(xs)


def level(pts, tau):
    lo, hi = min(y for _, y in pts), max(y for _, y in pts)
    total = area(pts)
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if area(below(pts, mid)) < tau * total else (lo, mid)
    return (lo + hi) / 2


M0 = hull([((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p in K0 for q in L0])
assert area(M0) >= area(K0) - 1e-12
LEVELS = []
for tau in TAUS:
    k, l = level(K0, tau), level(L0, tau)
    m = (k + l) / 2
    ck, cl = chord(K0, k), chord(L0, l)
    inner = ((ck[0] + cl[0]) / 2, (ck[1] + cl[1]) / 2)
    outer = chord(M0, m)
    assert outer[0] <= inner[0] + 1e-9 and inner[1] <= outer[1] + 1e-9
    LEVELS.append((tau, k, l, m, ck, cl, inner))

ALT = ("Three panels. Left: a triangle K with three horizontal chords that cut off one quarter, one half and three "
       "quarters of its area from below. Middle: a pentagon L of the same area with its three chords of the same "
       "kind. Right: the body M, half of the sum of K and L. At each of the three mean heights a thick chord, half of "
       "the sum of the two matched chords, lies in the chord of M at that height; where the chord of M is longer, the "
       "rest of it is drawn dashed, as at the lowest height.")


@figure("g26-brmk-match", size=(FULL, 2.3), panels=3, cols=3, alt=ALT)
def matchfig(a, b, c):
    for cv, body, name in ((a, K0, "K"), (b, L0, "L"), (c, M0, "M")):
        cv.view(-0.3, 2.3, -0.5, 2.1)
        cv.region(body, color="light", edge="ink")
        cv.label((1.95, 1.75), name, pos="center")
    for tau, k, l, m, ck, cl, inner in LEVELS:
        a.segment((ck[0], k), (ck[1], k), color="accent", width=1.4)
        b.segment((cl[0], l), (cl[1], l), color="accent", width=1.4)
        lo, hi = chord(M0, m)
        c.segment((lo, m), (hi, m), color="muted", dash="dashed")
        c.segment((inner[0], m), (inner[1], m), color="accent", width=1.4)
    tau, k, l, m, ck, cl, inner = LEVELS[1]
    a.label((ck[1], k), r"k(\tfrac12)", pos="right", size="footnotesize")
    b.label((cl[1], l), r"l(\tfrac12)", pos="right", gap=7, size="footnotesize")
    c.label((chord(M0, m)[1], m), r"m(\tfrac12)", pos="right", gap=7, size="footnotesize")
