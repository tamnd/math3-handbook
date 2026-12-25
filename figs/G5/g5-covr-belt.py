"""G5, Chapter 4, fig:covr-belt. The loop gamma^2 shrinks in the ball model of SO(3), seen in a plane.

The ball of radius pi is drawn as the unit disc, and opposite points of its boundary circle are one rotation. The
first crossing is the pair P = (0, 1), -P. The second crossing is the pair Q = (cos phi, sin phi), -Q. A frame with
the angle phi is the loop: the centre O to P, a jump to -P, a curve from -P to Q, a jump to -Q, and the segment from
-Q back to O. The curve from -P to Q is the quadratic Bezier curve with the control point 0.3 (Q - P) / 2. The frames
(a), (b), (c) have phi = 100, 180 and 248 degrees, so Q turns from near P round to near -P. Frame (d) is the loop after
the two crossings cancel: a teardrop from O towards P that stays inside the disc, with two smaller copies dashed.
The program checks that in each frame the jumps join opposite points of the circle, that each curve stays in the
closed disc and touches the circle only at its ends, that frames (a) to (c) cross the boundary twice and (d) not at
all, so the number of crossings mod 2 is 0 in every frame.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

P = np.array([0.0, 1.0])
O = np.zeros(2)
PHIS = (100, 180, 248)


def bez(p, c, q, n=60):
    s = np.linspace(0, 1, n)[:, None]
    return (1 - s) ** 2 * p + 2 * s * (1 - s) * c + s ** 2 * q


def frame(phi):
    q = np.array([math.cos(math.radians(phi)), math.sin(math.radians(phi))])
    strands = [np.linspace(O, P, 30), bez(-P, 0.3 * (q - P) / 2, q), np.linspace(-q, O, 30)]
    jumps = [(P, -P), (q, -q)]
    return q, strands, jumps


def teardrop(scale):
    t = np.linspace(0, 2 * math.pi, 121)
    pts = np.stack([0.6 * np.sin(t) * (1 - np.cos(t)) / 2, 0.85 * (1 - np.cos(t)) / 2], axis=1)
    return scale * pts


for phi in PHIS:
    q, strands, jumps = frame(phi)
    for a, b in jumps:
        assert np.allclose(a, -b) and abs(np.linalg.norm(a) - 1) < 1e-12
    crossings = 0
    for s in strands:
        r = np.linalg.norm(s, axis=1)
        assert np.all(r <= 1 + 1e-9)
        assert np.all(r[1:-1] < 1 - 1e-6)
        crossings += int(abs(r[-1] - 1) < 1e-9)
    assert np.allclose(strands[0][-1], jumps[0][0]) and np.allclose(strands[1][0], jumps[0][1])
    assert np.allclose(strands[1][-1], jumps[1][0]) and np.allclose(strands[2][0], jumps[1][1])
    assert crossings == 2 and crossings % 2 == 0
TD = teardrop(1.0)
assert np.allclose(TD[0], O) and np.allclose(TD[-1], O) and np.linalg.norm(TD, axis=1).max() < 1

ALT = ("Four discs in a row. In each, a loop starts at the centre. In the first, it runs up to the top of the circle, "
       "comes back in at the bottom, runs up to a point just left of the top, comes back in just right of the bottom "
       "and returns to the centre; the two crossing pairs are marked by filled and hollow dots. In the second, the "
       "hollow pair has turned to the left and right ends of the circle. In the third, the hollow pair is next to "
       "the filled pair, with a small bulge into the disc at the bottom. In the fourth, the loop is a thin teardrop "
       "inside the disc, with two smaller dashed copies that shrink to the centre.")


def mid_arrow(cv, pts):
    k = len(pts) // 2
    cv.path(pts[k - 2:k + 1], color="accent", width=1.2, arrow="->")


@figure("g5-covr-belt", size=(FULL, 1.5), panels=4, alt=ALT)
def plot(*cs):
    for cv in cs:
        cv.circle((0, 0), 1, color="ink", width=0.7)
        cv.point(O, r=1.4, color="muted")
    for cv, phi in zip(cs, PHIS):
        q, strands, _ = frame(phi)
        for s in strands:
            cv.path(s, color="accent", width=1.2)
            mid_arrow(cv, s)
        for pt in (P, -P):
            cv.point(pt, r=2.0)
        for pt in (q, -q):
            cv.point(pt, r=2.0, hollow=True)
        if phi == 180:
            cv.arc((0, 0), 1.18, 120, 160, color="muted", width=0.6, arrow="->")
            cv.arc((0, 0), 1.18, 300, 340, color="muted", width=0.6, arrow="->")
    d = cs[3]
    d.path(TD, color="accent", width=1.2)
    mid_arrow(d, TD[:61])
    for sc in (0.6, 0.3):
        d.path(teardrop(sc), color="accent", width=0.7, dash="dashed")
    cs[0].label(P, "P", pos="above right", size="footnotesize")
    cs[0].label(-P, "-P", pos="below right", size="footnotesize")
    cs[0].label(O, "I", pos="right", size="footnotesize")
