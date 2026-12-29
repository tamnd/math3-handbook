"""F11, Chapter 1, fig:mltt-based. Based path induction: the start a stays fixed and the free end y slides back.

The path p from a to y is a cubic Bezier curve, sampled at N parameters. Each of the three panels keeps the part
of p from the parameter 0 to a parameter s, for s = 1, 1/2 and 0. The program checks that the start of the kept
part is a in every panel, that the free end moves in each step while a does not, that the kept length falls, and
that the last kept part is the single point a, the path refl_a.
"""

import numpy as np

from mhb.figlib import FULL, figure

H = 1.15
W = FULL / 3                   # the width of a panel
STEPS = (1.0, 0.5, 0.0)        # the parameter of the free end in each panel
N = 61


def bezier(p0, p1, p2, p3, n=N):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.asarray(p, float) for p in (p0, p1, p2, p3))
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


def path(x0):
    return bezier((x0 + 0.25, 0.75), (x0 + 0.55, 0.05), (x0 + 1.05, 1.3), (x0 + 1.45, 0.5))


def kept(pts, s):
    return pts[: int(round(s * (N - 1))) + 1]


def length(pts):
    return float(np.linalg.norm(np.diff(pts, axis=0), axis=1).sum()) if len(pts) > 1 else 0.0


P0 = path(0.0)
PARTS = [kept(P0, s) for s in STEPS]
assert all(np.allclose(part[0], P0[0]) for part in PARTS)                         # a stays fixed
assert all(not np.allclose(u[-1], v[-1]) for u, v in zip(PARTS, PARTS[1:]))       # y moves
assert length(PARTS[0]) > length(PARTS[1]) > length(PARTS[2]) == 0.0
assert len(PARTS[2]) == 1                                                          # refl_a
assert all(path(i * W + 0.05)[:, 0].max() < (i + 1) * W for i in range(3))
BELOW = (r"C(y, p)", None, r"c : C(a, \mathrm{ref\mkern1mu l}_a)")
ALT = ("Three panels. On the left a curved path p from a fixed point a, drawn as a filled dot with a ring, to a "
       "free end y, with the motive C of y, p written below. In the middle y has slid half way back along p, and "
       "the rest of p is dashed. On the right y has reached a, the path is the constant path refl a, and the case "
       "c, an element of C of a, refl a, is written below. Arrows lead from each panel to the next.")


@figure("f11-mltt-based", size=(FULL, H), alt=ALT)
def based_figure(c):
    c.view(0, FULL, 0, H)
    for i, s in enumerate(STEPS):
        x0 = i * W + 0.05
        pts = path(x0)
        part = kept(pts, s)
        a = pts[0]
        if s < 1:
            c.curve(pts[len(part) - 1:], color="muted", width=0.5, dash="dashed")
        if len(part) > 1:
            c.curve(part, color="series1", width=0.9)
            k = (len(part) - 1) // 2
            c.path([part[k - 1], part[k + 1]], color="series1", width=0.9, arrow="->")
            c.label(part[int(np.argmax(part[:, 1]))] if s == 1 else part[k], "p",
                    pos="above" if s == 1 else "below", color="series1", size="footnotesize")
            c.point(part[-1], "y", pos="right" if s == 1 else "above right", color="series2")
        else:
            c.circle(a, 0.12, color="series1", width=0.7)
            c.label((a[0] + 0.02, a[1] + 0.12), r"\mathrm{ref\mkern1mu l}_a", pos="above",
                    color="series1", size="footnotesize")
        c.point(a, "a" if s > 0 else None, pos="left", color="ink")
        if s == 0:
            c.label((a[0] - 0.12, a[1]), "a", pos="left")
        c.circle(a, 0.06, color="ink", width=0.5)
        if BELOW[i]:
            c.label((i * W + W / 2, 0.06), BELOW[i], pos="center", size="footnotesize")
        if i < 2:
            c.arrow(((i + 1) * W - 0.22, H - 0.1), ((i + 1) * W + 0.02, H - 0.1), color="muted", width=0.6)
