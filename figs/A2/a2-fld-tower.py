"""A2, Chapter 1, fig:fld-tower. The tower Q in Q(sqrt 2) in Q(sqrt 2, sqrt 3), with degrees 2, 2 and 4.

Q(sqrt 2) has the basis 1, sqrt 2 over Q, and Q(sqrt 2, sqrt 3) has the basis 1, sqrt 3 over Q(sqrt 2). The products
of the two bases, 1, sqrt 2, sqrt 3, sqrt 6, are a basis over Q, so the degree is 2 * 2 = 4 (thm:fld-tower). The
program checks numerically that no small integer combination of 1, sqrt 2, sqrt 3, sqrt 6 is zero, a sign of the
independence that the text proves.
"""

import itertools
import math

from mhb.figlib import FULL, figure, style, tint

B = [1.0, math.sqrt(2), math.sqrt(3), math.sqrt(6)]
for c in itertools.product(range(-4, 5), repeat=4):
    if any(c):
        assert abs(sum(ci * bi for ci, bi in zip(c, B))) > 1e-3

ALT = ("Left: three boxes in a column, Q at the bottom, Q of root 2 in the middle and Q of root 2 and root 3 at the "
       "top, joined by lines marked 2 and 2, and a curved line from bottom to top marked 4. Right: a two by two "
       "grid with the rows 1 and root 3 and the columns 1 and root 2; its cells hold the products 1, root 2, "
       "root 3 and root 6.")


@figure("a2-fld-tower", size=(FULL, 2.2), panels=2, ratios=(1, 1.1), share=False, alt=ALT)
def tower(a, b):
    ys = [0, 1.6, 3.2]
    names = [r"\mathbb{Q}", r"\mathbb{Q}(\sqrt{2})", r"\mathbb{Q}(\sqrt{2}, \sqrt{3})"]
    for y, nm in zip(ys, names):
        a.rounded_rect(-1.1, y - 0.3, 1.1, y + 0.3, 0.12, color="ink", width=0.6, fill="white")
        a.label((0, y), nm, pos="center")
    for y0, y1 in zip(ys, ys[1:]):
        a.segment((0, y0 + 0.3), (0, y1 - 0.3), color="ink", width=0.6)
        a.label((0, (y0 + y1) / 2), "2", pos="right")
    a.path([(1.1, 0), (1.9, 0.8), (2.1, 1.6), (1.9, 2.4), (1.1, 3.2)], color="accent", width=style.VECTOR,
           smooth=True)
    a.label((2.1, 1.6), "4", pos="right", color="accent")
    a.caption = "degrees"
    w = 1.3
    cols, rows = [r"1", r"\sqrt{2}"], [r"1", r"\sqrt{3}"]
    prod = [[r"1", r"\sqrt{2}"], [r"\sqrt{3}", r"\sqrt{6}"]]
    for i in range(2):
        for j in range(2):
            y = (1 - i) * w
            b.path([(j * w, y), ((j + 1) * w, y), ((j + 1) * w, y + w), (j * w, y + w)], closed=True,
                   color="muted", width=0.5, fill=tint("accent", 0.85))
            b.label(((j + 0.5) * w, y + w / 2), prod[i][j], pos="center")
        b.label((-0.15, (1.5 - i) * w), rows[i], pos="left")
    for j in range(2):
        b.label(((j + 0.5) * w, 2 * w + 0.1), cols[j], pos="above")
    b.caption = "the basis of products"
