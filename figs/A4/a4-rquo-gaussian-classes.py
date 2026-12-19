"""A4, Chapter 2, fig:rquo-gaussian-classes. The nine classes of Z[i] modulo 3 as a 3 by 3 tile.

Two Gaussian integers are in one class modulo 3 exactly when their real parts and their imaginary parts agree modulo 3.
So the representatives a + bi with 0 <= a, b <= 2 tile the plane: each translate of the tile by 3m + 3ni holds one
point of each class. The program checks that the 49 points of the window fall into nine classes and that each whole
tile holds nine different classes.
"""

from mhb.figlib import FULL, figure, tint

LO, HI = -2, 5
POINTS = [(a, b) for a in range(LO, HI + 1) for b in range(LO, HI + 1)]


def cls(a, b):
    return (a % 3, b % 3)


assert len({cls(*p) for p in POINTS}) == 9
for m in (0, 1):
    for n in (0, 1):
        tile = [(a, b) for a in range(3 * m, 3 * m + 3) for b in range(3 * n, 3 * n + 3)]
        assert len({cls(*p) for p in tile}) == 9


def name(a, b):
    if b == 0:
        return str(a)
    bi = "i" if b == 1 else f"{b}i"
    return bi if a == 0 else f"{a}+{bi}"


ALT = ("An eight by eight grid of Gaussian integers, with dashed lines that cut the plane into three by three tiles. "
       "The tile with corners 0 and 2 + 2i is shaded, and its nine points are labelled 0, 1, 2, i, 1 + i, 2 + i, 2i, "
       "1 + 2i and 2 + 2i. Every other point is a small grey dot. Arrows from 0 to 3 and from 0 to 3i show the shifts "
       "that move the tile onto its neighbours.")


@figure("a4-rquo-gaussian-classes", size=(FULL, 2.9), alt=ALT)
def gaussian(c):
    c.region([(-0.5, -0.5), (2.5, -0.5), (2.5, 2.5), (-0.5, 2.5)], color="accent", k=0.85)
    for t in (-0.5, 2.5):
        c.segment((t, LO - 0.5), (t, HI + 0.5), color="muted", width=0.6, dash="dashed")
        c.segment((LO - 0.5, t), (HI + 0.5, t), color="muted", width=0.6, dash="dashed")
    for a, b in POINTS:
        inside = 0 <= a <= 2 and 0 <= b <= 2
        c.point((a, b), color="ink" if inside else "muted", r=2.4 if inside else 1.5)
        if inside:
            c.label((a, b), name(a, b), pos="below right" if a == 0 else "below", size="scriptsize", gap=3)
    c.arrow((0, 0), (3, 0), color="accent", width=0.8)
    c.arrow((0, 0), (0, 3), color="accent", width=0.8)
    c.label((2.78, 0.05), "3", pos="above", color="accent", size="footnotesize")
    c.label((0.05, 2.78), "3i", pos="left", color="accent", size="footnotesize")
    c.text((HI + 0.9, 1), r"one point of each", pos="right", size="footnotesize")
    c.text((HI + 0.9, 0.4), r"class in every tile", pos="right", size="footnotesize")
