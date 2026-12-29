"""F11, Chapter 4, fig:uafe-two-loops. The universe U_0 near the point 2, with the loops refl and ua(exch).

The universe is a shaded oval with the point 2 in it. Two loops start and end at 2: refl on the left and ua(exch)
on the right. Beside each loop a small picture shows what transport along it does to the two elements of 2: the
identity matching on the left and the exchange on the right. The program checks that both loops are closed at the
point, that each turns once around a point inside it, and that the two matchings are the identity and the exchange.
"""

import numpy as np

from f11uafe import mid_arrow, petal, shorten, winding
from mhb.figlib import figure

W, H = 5.4, 2.0
P = np.array([2.7, 0.5])
L, R = petal(P, 132, 1.15, 24), petal(P, 48, 1.15, 24)
IL, IR = P + 0.6 * np.array([np.cos(np.radians(132)), np.sin(np.radians(132))]), \
    P + 0.6 * np.array([np.cos(np.radians(48)), np.sin(np.radians(48))])
assert np.allclose(L[0], P) and np.allclose(L[-1], P) and np.allclose(R[0], P) and np.allclose(R[-1], P)
assert abs(winding(L[:-1], IL)) == 1 and abs(winding(R[:-1], IR)) == 1
T = np.linspace(0, 2 * np.pi, 120, endpoint=False)
OVAL = np.stack([2.7 + 1.35 * np.cos(T), 1.0 + 0.92 * np.sin(T)], axis=1)
assert all(((x - 2.7) / 1.35) ** 2 + ((y - 1.0) / 0.92) ** 2 < 1 for x, y in np.vstack([L, R]))
MATCH = {"refl": (0, 1), "exch": (1, 0)}
assert all(MATCH["refl"][b] == b for b in (0, 1)) and all(MATCH["exch"][b] != b for b in (0, 1))
ALT = ("A shaded oval labelled U zero with a point labelled 2 near its bottom. Two loops in the shape of "
       "petals start and end at the point: the left one is labelled refl of 2, the right one ua of exch. At the far "
       "left, a small picture has two dots 0 and 1 joined by two parallel arrows to two dots 0 and 1. At the far "
       "right, the same picture has crossed arrows, from 0 to 1 and from 1 to 0.")


def matching(c, x0, m, color):
    """The two elements of 2 at x0 and their images at x0 + 0.55 under the matching m."""
    ys = {0: 1.3, 1: 0.7}
    for b in (0, 1):
        c.point((x0, ys[b]), f"{b}_{{\\mathbf{{2}}}}", pos="left", size="scriptsize", color="ink")
        c.point((x0 + 0.55, ys[b]), f"{b}_{{\\mathbf{{2}}}}", pos="right", size="scriptsize", color="ink")
        p, q = shorten((x0, ys[b]), (x0 + 0.55, ys[m[b]]), 0.07)
        c.arrow(p, q, color=color, width=0.7)


@figure("f11-uafe-two-loops", size=(0.9 * W, 0.9 * H), alt=ALT)
def two_loops(c):
    c.view(0, W, 0, H)
    c.region(OVAL, color="muted")
    c.label((2.7, 1.68), r"\mathcal{U}_0", pos="center", size="footnotesize")
    c.curve(L, color="series1", width=0.9)
    mid_arrow(c, L, color="series1", at=0.25)
    c.curve(R, color="series2", width=0.9)
    mid_arrow(c, R, color="series2", at=0.25)
    c.label(L[len(L) // 2], r"\mathrm{ref\mkern1mu l}_{\mathbf{2}}", pos="above left", color="series1",
            size="footnotesize")
    c.label(R[len(R) // 2], r"\mathrm{ua}(\mathrm{exch})", pos="above right", color="series2",
            size="footnotesize")
    c.point(P, r"\mathbf{2}", pos="below", gap=3.0)
    matching(c, 0.3, MATCH["refl"], "series1")
    matching(c, 4.55, MATCH["exch"], "series2")
