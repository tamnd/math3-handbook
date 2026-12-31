"""D13, Chapter 13, fig:zsl-add. Three old lines in general position make 7 regions. A new line H (accent) meets the
old lines in 3 points, so H itself is cut into 4 pieces, and each piece cuts one old region (shaded) in two: the new
arrangement has 7 + 4 = 11 regions. Checked below: the meeting points are computed and lie inside the disc, the
grid of sign vectors gives 7 regions before and 11 after, exactly 4 old regions meet H, and the shaded polygons are
those regions clipped to the disc."""

import math
from itertools import combinations

import numpy as np

from mhb.figlib import figure

R = 2.2
OLD = [(np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]), 0.6) for a in (90.0, 210.0, 330.0)]
HN = np.array([math.cos(math.radians(73.0)), math.sin(math.radians(73.0))])
HC = 0.55
ALL = OLD + [(HN, HC)]


def chord(nrm, c):
    y0 = c * nrm
    d = np.array([-nrm[1], nrm[0]])
    h = math.sqrt(R * R - c * c)
    return y0 - h * d, y0 + h * d


def codes(lines, step=0.01):
    g = np.arange(-R, R, step) + 0.0037
    X, Y = np.meshgrid(g, g + 0.0021)
    m = X * X + Y * Y < R * R
    X, Y = X[m], Y[m]
    code = np.zeros(X.shape, dtype=np.int64)
    for k, (nrm, c) in enumerate(lines):
        code |= ((nrm[0] * X + nrm[1] * Y > c).astype(np.int64) << k)
    return code


assert len(np.unique(codes(OLD))) == 7
assert len(np.unique(codes(ALL))) == 11

MEET = [np.linalg.solve(np.array([nrm, HN]), [c, HC]) for nrm, c in OLD]
for p in MEET:
    assert np.linalg.norm(p) < 0.8 * R
for (n1, c1), (n2, c2) in combinations(OLD, 2):     # H misses the old vertices
    v = np.linalg.solve(np.array([n1, n2]), [c1, c2])
    assert abs(HN @ v - HC) > 0.25


def clip(poly, nrm, c, keep):
    """Sutherland-Hodgman: the part of a convex polygon where keep * (nrm . x - c) >= 0."""
    out = []
    for i in range(len(poly)):
        p, q = poly[i], poly[(i + 1) % len(poly)]
        fp, fq = keep * (nrm @ p - c), keep * (nrm @ q - c)
        if fp >= 0:
            out.append(p)
        if fp * fq < 0:
            out.append(p + fp / (fp - fq) * (q - p))
    return out


DISC = [R * np.array([math.cos(t), math.sin(t)]) for t in np.linspace(0, 2 * math.pi, 240, endpoint=False)]


def region(signs):
    poly = DISC
    for (nrm, c), s in zip(OLD, signs):
        poly = clip(poly, nrm, c, s)
    return poly


# the old regions that H meets: the sign vectors of the old lines at points of H between and beyond MEET
d = np.array([-HN[1], HN[0]])
ts = sorted(float((p - HC * HN) @ d) for p in MEET)
h = math.sqrt(R * R - HC * HC)
probe = [(-h + ts[0]) / 2, (ts[0] + ts[1]) / 2, (ts[1] + ts[2]) / 2, (ts[2] + h) / 2]
CUT = []
for t in probe:
    x = HC * HN + t * d
    CUT.append(tuple(1 if nrm @ x > c else -1 for nrm, c in OLD))
assert len(set(CUT)) == 4

ALT = ("A disc with three thin lines that make a triangle, and a thick new line H that crosses all three. The four "
       "old regions that H passes through are shaded. H meets the old lines in three dots. Under the disc: "
       "7 + 4 = 11.")


@figure("d13-zsl-add", size=(2.6, 2.6), aspect="equal", alt=ALT)
def add(c):
    for s in CUT:
        c.region([tuple(p) for p in region(s)])
    for nrm, c0 in OLD:
        p, q = chord(nrm, c0)
        c.segment(tuple(p), tuple(q), width=0.9)
    p, q = chord(HN, HC)
    c.segment(tuple(p), tuple(q), color="accent", width=1.8)
    for m in MEET:
        c.point(tuple(m))
    c.label(tuple(p - 0.12 * d), "H", pos="below")
    c.label((0, -R - 0.3), "7 + 4 = 11", pos="center")
