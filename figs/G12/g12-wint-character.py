"""G12, Chapter 9, fig:wint-character.

Curves on which |tr g|^2 - 1, the character of dimension 8, is constant on the triangle T/W of SU(3).

The program checks the values 8 at the corners and -1 in the middle, that the function equals the sum over the six roots
plus 2, that it is symmetric under the turns of the triangle, and that it grows on each ray from the middle.
"""

import math

import numpy as np

from _mtor import P1, P2, flat
from mhb.figlib import figure, tint

C = 2 * math.pi / 3 * np.array([[0, 0, 0], [1, 1, -2], [2, -1, -1]])
TRI = flat(C)
MID = TRI.mean(axis=0)


def chi(p):
    """The character at points of the plane of the angles."""
    p = np.asarray(p, float)
    t = p[..., :1] * P1 + p[..., 1:] * P2
    v = abs(np.exp(1j * t).sum(axis=-1)) ** 2 - 1
    w = 2 + 2 * sum(np.cos(t[..., i] - t[..., j]) for i, j in ((0, 1), (0, 2), (1, 2)))
    assert np.allclose(v, w)
    return v


assert np.allclose(chi(TRI), 8) and abs(chi(MID) + 1) < 1e-12


def edge(a):
    """The distance from the middle to the boundary in the direction a."""
    d = np.array([math.cos(a), math.sin(a)])
    best = math.inf
    for i in range(3):
        n = MID - (TRI[(i + 1) % 3] + TRI[(i + 2) % 3]) / 2      # from the edge to the middle
        if d @ n < -1e-12:
            best = min(best, -(n @ n) / (d @ n))
    return best


ANG = 2 * math.pi * np.arange(1440) / 1440
END = np.array([edge(a) for a in ANG])
DIR = np.stack([np.cos(ANG), np.sin(ANG)], axis=1)
S = np.linspace(0, 1, 401)
RAYS = chi(MID + (S[:, None] * END[None, :])[..., None] * DIR[None, :, :])
assert (np.diff(RAYS, axis=0) > -1e-9).all() and np.allclose(np.roll(RAYS, 480, axis=1), RAYS)
assert np.isclose(RAYS[-1].min(), 0, atol=1e-6)                     # the middle of each edge
LEVELS = (-0.5, 0, 2, 4, 6)


def arcs(level):
    """The curves chi = level, as lists of points."""
    pts = []
    for j in range(len(ANG)):
        if RAYS[-1, j] < level - 1e-9:
            pts.append(None)
            continue
        i = min(int(np.searchsorted(RAYS[:, j], level)), 400)
        lo, hi = RAYS[i - 1, j], RAYS[i, j]
        s = S[i - 1] + (S[i] - S[i - 1]) * min(1, (level - lo) / (hi - lo))
        pts.append(MID + s * END[j] * DIR[j])
    if None not in [p if p is None else 1 for p in pts]:
        return [pts + pts[:1]]
    start = next(j for j in range(len(pts)) if pts[j] is None)
    out, run = [], []
    for j in range(start, start + len(pts) + 1):
        p = pts[j % len(pts)]
        if p is None:
            if len(run) > 1:
                out.append(run)
            run = []
        else:
            run.append(p)
    return out


CURVES = {k: arcs(k) for k in LEVELS}
assert [len(CURVES[k]) for k in LEVELS] == [1, 1, 3, 3, 3]
ALT = ("A triangle with 8 at each corner and -1 at the point in the middle. Closed curves run around the middle, and arcs run "
       "around each corner. Their ends on one side carry the numbers 6, 4, 2, 0, 2, 4 and 6.")


@figure("g12-wint-character", size=(3.3, 3.3), alt=ALT)
def picture(c):
    c.path(TRI, closed=True, color="ink", width=1.0, fill=tint("accent", 0.88))
    for k, runs in CURVES.items():
        for run in runs:
            c.path(run[::4] + run[-1:], color="accent", width=0.9)
    for p, pos in zip(TRI, ("below", "above", "right")):
        c.point(p, r=1.8)
        c.label(p, "8", pos=pos, gap=5)
    c.point(MID, r=1.8)
    c.label(MID, "-1", pos="below", gap=4)
    a, b = TRI[0], TRI[1]                                          # theta_1 = theta_2
    for k in LEVELS[1:]:
        s = math.acos(k / 4 - 1) / (2 * math.pi)                    # chi = 4 + 4 cos(2 pi s) at a + s(b - a)
        for u in {round(s, 9), round(1 - s, 9)}:
            q = a + u * (b - a)
            assert abs(chi(q) - k) < 1e-6
            c.label(q, str(k), pos="left", gap=4, size="footnotesize")
