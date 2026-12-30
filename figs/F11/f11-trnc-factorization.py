"""F11, Chapter 7, fig:trnc-factorization. Two factorizations of f : Fin(6) -> Fin(4) with the values 0, 2, 0, 3, 2, 0.

The top row is the image factorization Fin(6) -> im(f) -> Fin(4): the middle column has one point for each value that
f takes, so three points, a line goes from each k to the point of f(k), and a line goes from each point of im(f) to its
value. The bottom row is the factorization through im_0(f), the type of all pairs (b, x) with f(x) = b: it has six
points, the first map is the identity, and the second is f. The program computes both rows from the list of values,
checks that each composite is f, that the first map of the top row hits every point and the second map is injective,
and that every label keeps clear of every line.
"""

import numpy as np

from f11trnc import clear, spot
from mhb.figlib import figure

W, H = 4.5, 3.45
F = [0, 2, 0, 3, 2, 0]
IM = sorted(set(F))
XC = [0.75, 2.25, 3.75]
STEP = 0.2


def column(n, yc):
    """The heights of n points, top to bottom, STEP apart and centered at yc."""
    return [yc + STEP * ((n - 1) / 2 - i) for i in range(n)]


ROWS = []
for yc, mid in ((2.35, "im"), (0.75, "im0")):
    a = column(6, yc)
    b = column(4, yc)
    if mid == "im":
        m = column(len(IM), yc)
        h = [IM.index(v) for v in F]
        g = IM
    else:
        m = column(6, yc)
        h = list(range(6))
        g = F
    assert [g[h[k]] for k in range(6)] == F
    ROWS.append((a, m, b, h, g, yc))
_, _, _, H0, G0, _ = ROWS[0]
assert sorted(set(H0)) == list(range(len(IM))) and len(set(G0)) == len(G0)
LINES = []
SEGS = []
for a, m, b, h, g, _ in ROWS:
    for k in range(6):
        SEGS.append(((XC[0] + 0.07, a[k]), (XC[1] - 0.07, m[h[k]])))
    for j in range(len(m)):
        SEGS.append(((XC[1] + 0.07, m[j]), (XC[2] - 0.07, b[g[j]])))
LINES = [np.array(s) for s in SEGS]
HEAD = []
LABS = []
for r, (names, maps) in enumerate(((("\\mathrm{Fin}(6)", "\\mathrm{im}(f)", "\\mathrm{Fin}(4)"), ("h_f", "g_f")),
                                   (("\\mathrm{Fin}(6)", "\\mathrm{im}_0(f)", "\\mathrm{Fin}(4)"),
                                    ("\\mathrm{id}", "f")))):
    a, m, b, h, g, yc = ROWS[r]
    yt = yc + STEP * 2.5 + 0.28
    for x, t in zip(XC, names):
        LABS.append((np.array([x, yt]), (0.27, 0.065), t, "footnotesize"))
    for i in range(2):
        p, q = (XC[i] + 0.36, yt), (XC[i + 1] - 0.36, yt)
        HEAD.append((p, q))
        LABS.append((spot(((p[0] + q[0]) / 2, yt), "above", (0.1, 0.05), 0.03), (0.1, 0.05), maps[i], "scriptsize"))
    for k in range(6):
        LABS.append((spot((XC[0], a[k]), "left", (0.04, 0.05), 0.07), (0.04, 0.05), str(k), "scriptsize"))
    for v in range(4):
        LABS.append((spot((XC[2], b[v]), "right", (0.04, 0.05), 0.07), (0.04, 0.05), str(v), "scriptsize"))
ALL = LINES + [np.array(s) for s in HEAD]
for q, half, t, _ in LABS:
    assert clear(q, half, ALL), t
    assert half[0] < q[0] < W - half[0] and half[1] < q[1] < H - half[1]
ALT = ("Two rows of three columns of dots. Top row: Fin 6 with dots 0 to 5, then im of f with three dots, then Fin 4 "
       "with dots 0 to 3, and arrows h f and g f between the column names. Lines send 0, 2 and 5 to the first dot of "
       "the image, 1 and 4 to the second, and 3 to the third; the image dots go to 0, 2 and 3 of Fin 4, and nothing "
       "goes to 1. Bottom row: Fin 6, then im zero of f with six dots, joined by horizontal lines for the identity, "
       "then lines from these six dots to the values 0, 2, 0, 3, 2, 0 in Fin 4.")


@figure("f11-trnc-factorization", size=(W, H), alt=ALT)
def factorization(c):
    c.view(0, W, 0, H)
    c.segment((0.15, 1.74), (W - 0.15, 1.74), color="light", width=0.5)
    for p, q in SEGS:
        c.segment(p, q, color="muted", width=0.6)
    for p, q in HEAD:
        c.arrow(p, q, color="ink", width=0.6)
    for a, m, b, h, g, _ in ROWS:
        for y in a:
            c.point((XC[0], y), r=2.0)
        for y in m:
            c.point((XC[1], y), r=2.0, color="series1")
        for y in b:
            c.point((XC[2], y), r=2.0)
    for q, _, t, size in LABS:
        c.label(q, t, pos="center", size=size)
