"""D2, Chapter 4, fig:qan-q-vandermonde. The q-Vandermonde identity by cutting a path.

The word has m = 4 letters before the cut and n = 4 after it, with k = 3 ones in all. The path crosses the dashed
line x + y = m at the point (j, m - j), here with j = 1. The cells above the path are the cells above the first part,
the cells above the second part, and a full rectangle of j (n - k + j) cells. The method: the program computes the
three sets of cells for the word 01001101 and checks that their sizes add up to inv of the whole word.
"""

from mhb.figlib import WIDE, figure, style, tint

U = [0, 1, 0, 0, 1, 0, 1, 0]
MM, NN = 4, 4
K = sum(U)
J = sum(U[:MM])
TOP = len(U) - K


def inv(u):
    return sum(u[i] > u[j] for i in range(len(u)) for j in range(i + 1, len(u)))


def path(u):
    pts = [(0, 0)]
    for a in u:
        x, y = pts[-1]
        pts.append((x + 1, y) if a else (x, y + 1))
    return pts


def above(u, top):
    cells, x, h = [], 0, 0
    for a in u:
        if a:
            cells += [(x, y) for y in range(h, top)]
            x += 1
        else:
            h += 1
    return cells


ALL = above(U, TOP)
CUT = path(U)[MM]
assert CUT == (J, MM - J)
RECT = [(x, y) for (x, y) in ALL if x < J and y >= MM - J]
FIRST = [(x, y) for (x, y) in ALL if x < J and y < MM - J]
SECOND = [(x, y) for (x, y) in ALL if x >= J]
assert len(RECT) == J * (NN - K + J)
assert len(FIRST) == inv(U[:MM]) and len(SECOND) == inv(U[MM:])
assert len(ALL) == inv(U) == len(RECT) + len(FIRST) + len(SECOND)

ALT = ("A grid 3 cells wide and 5 high with a staircase path from the bottom left to the top right corner. A dashed "
       "diagonal line crosses the path at the point (1, 3). The cells above the path in the first column and above "
       "height 3 form a dark shaded rectangle of 2 cells; the other cells above the path are lightly shaded.")


@figure("d2-qan-q-vandermonde", size=(WIDE, 2.3), alt=ALT)
def vdm(c):
    for (x, y) in ALL:
        k = 0.35 if (x, y) in RECT else 0.75
        c.polygon([(x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1)], fill=tint("accent", k), color="light",
                  width=style.CTRL)
    for t in range(K + 1):
        c.segment((t, 0), (t, TOP), color="light", width=style.CTRL)
    for t in range(TOP + 1):
        c.segment((0, t), (K, t), color="light", width=style.CTRL)
    c.segment((-0.5, MM + 0.5), (MM + 0.3, -0.3), color="muted", dash="dashed", width=style.CTRL)
    c.polyline(path(U), color="ink", width=style.VECTOR)
    c.point(CUT, color="accent")
    c.label(CUT, r"(j, m - j)", pos=-25, size="footnotesize", halo=True)
    c.label((K + 0.2, TOP), r"(k, m + n - k)", pos="right", size="footnotesize")
    c.label((0, 0), r"(0, 0)", pos="left", size="footnotesize")
    c.label((MM + 0.3, -0.3), r"x + y = m", pos="right", size="footnotesize", color="muted")
