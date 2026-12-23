"""G13, Chapter 11, fig:flm-descent. A descent datum: modules over the rings A, B, B (x) B and B (x) B (x) B."""

from mhb.figlib import FULL, figure

XS = [0.0, 1.9, 4.9, 9.3]
RINGS = ["A", "B", r"B \otimes B", r"B \otimes B \otimes B"]
HALF = [0.28, 0.28, 0.72, 1.15]                       # half of the width of each ring
UP = 1.75


def insert(word, i):
    return word[:i] + (1,) + word[i:]


for n in range(1, 3):                                 # the maps e_i insert a 1, and e_j e_i = e_i e_{j-1} for i < j
    w = tuple(range(2, n + 2))
    for j in range(n + 2):
        for i in range(j):
            assert insert(insert(w, i), j) == insert(insert(w, j - 1), i)
ALT = ("Below, a row of four rings with one, two and three arrows between them. Above A stands M and above B stands N. Above the third "
       "ring an arrow goes from one module to another one. Above the last ring three modules form a triangle of arrows.")


@figure("g13-flm-descent", size=(FULL, 2.6), alt=ALT)
def descent(c):
    for k, (x, r) in enumerate(zip(XS, RINGS, strict=True)):
        c.label((x, 0), r, pos="center")
        if k < 3:
            for i in range(k + 1):
                y = 0.2 * (i - k / 2)
                c.arrow((x + HALF[k] + 0.1, y), (XS[k + 1] - HALF[k + 1] - 0.1, y), color="ink", width=0.8)
        c.segment((x, 0.35), (x, UP - (0.35 if k < 3 else 0.35)), color="muted", width=0.5, dash="dashed")
    c.label((XS[0], UP), "M", pos="center", color="accent")
    c.label((XS[1], UP), "N", pos="center", color="accent")
    c.arrow((XS[0] + 0.35, UP), (XS[1] - 0.35, UP), color="muted", width=0.8)
    x, top = XS[2], UP + 1.6
    c.label((x, UP), r"N \otimes B", pos="center", color="accent")
    c.label((x, top), r"B \otimes N", pos="center", color="accent")
    c.arrow((x, UP + 0.3), (x, top - 0.3), color="accent", width=1.1)
    c.label((x, (UP + top) / 2), r"\varphi", pos="right", gap=4)
    for y in (UP, top):
        c.arrow((XS[1] + 0.3, UP + 0.12 * (y > UP)), (x - 0.85, y), color="muted", width=0.8)
    x = XS[3]
    p, q, r = (x - 1.75, UP), (x + 1.75, UP), (x, top)
    c.label(p, r"N \otimes B \otimes B", pos="center", color="accent")
    c.label(q, r"B \otimes B \otimes N", pos="center", color="accent")
    c.label(r, r"B \otimes N \otimes B", pos="center", color="accent")
    c.arrow((p[0] + 0.35, p[1] + 0.3), (r[0] - 0.45, r[1] - 0.3), color="accent", width=1.1)
    c.arrow((r[0] + 0.45, r[1] - 0.3), (q[0] - 0.35, q[1] + 0.3), color="accent", width=1.1)
    c.arrow((p[0] + 1.2, UP), (q[0] - 1.2, UP), color="accent", width=1.1)
    c.label((p[0] + 0.85, (UP + top) / 2), r"\varphi_{12}", pos="left", gap=6)
    c.label((q[0] - 0.85, (UP + top) / 2), r"\varphi_{23}", pos="right", gap=6)
    c.label((x, UP), r"\varphi_{13}", pos="above", gap=5)
