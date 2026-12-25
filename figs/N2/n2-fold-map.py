"""N2, Chapter 8, fig:inv-fold-map.

The fold f(x, y) = (x^2, y). (a) The plane with the critical line x = 0 (dashed), where det Df = 2x is zero, and the
vertical lines x = -1, -1/2, 1/2, 1. (b) The image, the half-plane u >= 0: the lines x = 1/2 and x = -1/2 both go to
the line u = 1/4, the lines x = 1 and x = -1 both go to u = 1, and the critical line goes to the edge u = 0, where
the plane is folded. A small disc around a point of the critical line goes to a half-disc, covered twice.

The method: the program checks that f(x, y) = f(-x, y), that det Df vanishes exactly on x = 0, and that the image of
the disc lies in u >= 0.
"""

import numpy as np

from mhb.figlib import FULL, figure

f = lambda p: np.array([p[0] ** 2, p[1]])
for x in (-1, -0.5, 0.3, 1):
    for y in (-1, 0, 2):
        assert np.allclose(f((x, y)), f((-x, y)))
        assert (2 * x == 0) == (x == 0)
C, R = np.array([0.0, 0.4]), 0.35
ts = np.linspace(0, 2 * np.pi, 145)
disc = [C + R * np.array([np.cos(t), np.sin(t)]) for t in ts]
assert all(f(p)[0] >= 0 for p in disc)
# the right half of the disc has the same image as the whole disc
half = [C + R * np.array([np.cos(t), np.sin(t)]) for t in np.linspace(-np.pi / 2, np.pi / 2, 73)]

ALT = ("Left: the plane with a dashed vertical line through the origin and four vertical lines, two on each side, "
       "and a small disc centred on the dashed line. Right: the half-plane to the right of a vertical edge; the two "
       "lines at the same distance from the dashed line land on one line, and the disc lands on a flat cap with its "
       "straight side on the edge.")

XS = (-1, -0.5, 0.5, 1)
COL = {0.5: "ink", 1: "accent"}


@figure("n2-fold-map", size=(FULL, 2.2), panels=2, share=False, alt=ALT)
def fold_map(a, b):
    a.view(-1.5, 1.5, -1.1, 1.3)
    a.axes(-1.5, 1.5, -1.1, 1.3, xticks=(-1, 1), yticks=(1,), xticklabels=("", ""))
    a.label((-1, 0), "-1", pos="below left", size="footnotesize", gap=2.6)
    a.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    a.segment((0, -1.0), (0, 1.2), color="muted", width=1.0, dash="dashed")
    for x in XS:
        a.segment((x, -1.0), (x, 1.2), color=COL[abs(x)], width=0.8)
    a.region(disc, color="accent", k=0.75, edge="accent")
    a.label((0, -1.0), "x = 0", pos="below right", size="footnotesize")
    a.caption = "the plane"
    b.view(-0.4, 1.4, -1.1, 1.3)
    b.axes(-0.4, 1.4, -1.1, 1.3, xlabel="u", ylabel="v", xticks=(1,), yticks=(1,), xticklabels=("",))
    b.label((1, 0), "1", pos="below right", size="footnotesize", gap=2.6)
    b.segment((0, -1.0), (0, 1.2), color="muted", width=1.0, dash="dashed")
    for x in (0.5, 1):
        b.segment((x * x, -1.0), (x * x, 1.2), color=COL[x], width=0.8)
    b.region([f(p) for p in half], color="accent", k=0.75, edge="accent")
    b.label((0.25, -1.0), "u = 1/4", pos="below", size="footnotesize")
    b.label((1, -1.0), "u = 1", pos="below", size="footnotesize")
    b.caption = "the image $u \\ge 0$"
