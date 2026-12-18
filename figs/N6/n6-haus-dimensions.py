"""N6, Chapter 13, fig:haus-dimensions. The dimensions of the sets of the chapter.

Each row is a set; the bar runs from 0 to its Hausdorff dimension, and a hollow ink marker gives the box-counting
dimension where the two differ. The values: a finite set 0; {1/n : n >= 1} Hausdorff 0 (it is countable) and box 1/2
(exr:haus-one-over-n); the rationals in [0, 1] Hausdorff 0 and box 1; the Cantor set log 2/log 3 = 0.6309; the Koch
curve log 4/log 3 = 1.2619; the Sierpinski triangle log 3/log 2 = 1.5850; the Sierpinski carpet log 8/log 3 =
1.8928; the unit square 2. For the self-similar sets both dimensions equal the similarity dimension (thm:haus-self-
similar and exr:haus-cantor-box).

The program computes the similarity dimensions by bisection and checks them against the closed forms.
"""

import math

from mhb.figlib import FULL, figure


def root(r, tol=1e-14):
    lo, hi = 0.0, 4.0
    while hi - lo > tol:
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if sum(x ** mid for x in r) > 1 else (lo, mid)
    return (lo + hi) / 2


ROWS = [
    (r"\text{a finite set}", 0.0, None),
    (r"\{1/n\}", 0.0, 0.5),
    (r"\mathbb{Q} \cap [0, 1]", 0.0, 1.0),
    (r"\text{Cantor set}", root([1 / 3] * 2), None),
    (r"\text{Koch curve}", root([1 / 3] * 4), None),
    (r"\text{Sierpi\'nski triangle}", root([1 / 2] * 3), None),
    (r"\text{Sierpi\'nski carpet}", root([1 / 3] * 8), None),
    (r"\text{unit square}", 2.0, None),
]
for (_, d, _), want in zip(ROWS[3:7], (math.log(2) / math.log(3), math.log(4) / math.log(3),
                                       math.log(3) / math.log(2), math.log(8) / math.log(3))):
    assert abs(d - want) < 1e-12
assert abs(root([1 / 2] * 4) - 2) < 1e-12

ALT = ("A horizontal bar chart with eight rows: a finite set, the set of reciprocals 1 over n, the rationals in "
       "the unit interval, the Cantor set, the Koch curve, the Sierpinski triangle, the Sierpinski carpet and "
       "the unit square. The bars grow from 0 to 2 down the rows. The first three rows have no bar but a filled "
       "dot at 0. The second and third rows also carry hollow markers at 1/2 and at 1 for the box-counting "
       "dimension.")


@figure("n6-haus-dimensions", size=(FULL, 2.4), aspect="auto", alt=ALT)
def dimensions(c):
    n = len(ROWS)
    c.axes(0, 2, -n + 0.4, 0.6, xlabel=r"\dim", ylabel="", xticks=[0, 0.5, 1, 1.5, 2],
           xticklabels=["0", r"\tfrac12", "1", r"\tfrac32", "2"], yticks=(), origin=(0, -n + 0.4), over=0.12,
           zero="")
    for i, (name, d, box) in enumerate(ROWS):
        y = -i
        c.label((0, y), name, pos="left", size="footnotesize")
        if d > 0:
            c.region([(0, y - 0.3), (d, y - 0.3), (d, y + 0.3), (0, y + 0.3)], color="accent", k=0.55, edge="accent")
            c.label((d, y), f"{d:.4f}" if d != 2 else "2", pos="right", size="footnotesize")
        else:
            c.point((0, y), color="accent")
        if box is not None:
            c.point((box, y), hollow=True)
    c.view(-1.3, 2.35, -n + 0.1, 0.9)
