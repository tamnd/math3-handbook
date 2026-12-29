"""F11, Chapter 9, fig:hfib-long-exact. The long exact sequence of a pointed map as a staircase.

Rows for k = 2, 1, 0 from top to bottom, each with pi_k(F) -> pi_k(E) -> pi_k(B) and the maps pi_k(i) and pi_k(f).
A curved arrow d_k goes from pi_(k+1)(B) at the right end of row k + 1 to pi_k(F) at the left end of row k; the
arrow d_2 comes from dots above the top row. On the right, words say which rows consist of groups and which of
pointed sets. The program checks that each curved arrow starts under the right column, one row up, ends over the
left column, and stays in the gap between the two rows away from the two end columns, so that it meets no name.
"""

import numpy as np

from mhb.figlib import figure

W, H = 4.8, 2.45
XS = [0.55, 1.95, 3.35]                    # the columns of F, E and B
ROWS = {2: 1.69, 1: 1.07, 0: 0.45}         # the height of row k
TOP = 2.3                                   # the height of the dots
HW = 0.33                                   # the half width of a name
NAMES = ["F", "E", "B"]


def diag(k):
    """The connecting arrow into row k: a cubic Bezier curve from below pi_(k+1)(B), level across the middle of the
    gap between the rows, and down into pi_k(F) from above."""
    y1 = ROWS[k + 1] if k + 1 in ROWS else TOP
    mid = (y1 + ROWS[k]) / 2
    p0, p1 = np.array([XS[2], y1 - 0.13]), np.array([XS[2], mid])
    p2, p3 = np.array([XS[0], mid]), np.array([XS[0], ROWS[k] + 0.13])
    t = np.linspace(0, 1, 81)[:, None]
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t ** 2 * p2 + t ** 3 * p3


for k in ROWS:
    pts = diag(k)
    y1 = ROWS[k + 1] if k + 1 in ROWS else TOP
    assert np.allclose(pts[0], (XS[2], y1 - 0.13)) and np.allclose(pts[-1], (XS[0], ROWS[k] + 0.13))
    inner = pts[(pts[:, 0] > XS[0] + HW) & (pts[:, 0] < XS[2] - HW)]
    assert np.all(inner[:, 1] > ROWS[k] + 0.2) and np.all(inner[:, 1] < y1 - 0.2)   # clear of the names


ALT = ("Three rows. The top row is pi_2(F), pi_2(E), pi_2(B), the middle row the same with 1, the bottom row the "
       "same with 0, with arrows pi_k(i) and pi_k(f) along each row. Curved arrows labeled partial_1 and "
       "partial_0 go from the right end of a row to the left end of the row below it, and partial_2 comes from "
       "dots at the top right. On the right: groups for the top two rows, pointed sets for the bottom row.")


@figure("f11-hfib-long-exact", size=(W, H), alt=ALT)
def long_exact(c):
    c.view(0, W, 0.2, H)
    for k, y in ROWS.items():
        for j in range(3):
            c.label((XS[j], y), rf"\pi_{k}({NAMES[j]})", pos="center")
        for j, m in ((0, "i"), (1, "f")):
            p, q = np.array([XS[j] + HW, y]), np.array([XS[j + 1] - HW, y])
            c.arrow(p, q, width=0.6)
            c.label((p + q) / 2, rf"\pi_{k}({m})", pos="above", size="footnotesize", gap=2.0)
        pts = diag(k)
        c.path(pts, color="accent", width=0.6, arrow="->")
        c.label(pts[40], rf"\partial_{k}", pos="above", size="footnotesize", color="accent", gap=1.5)
    c.label((XS[2], TOP), r"\cdots", pos="center")
    c.text((W - 0.38, (ROWS[2] + ROWS[1]) / 2), "groups", size="footnotesize", color="muted")
    c.text((W - 0.38, ROWS[0]), "pointed sets", size="footnotesize", color="muted")
