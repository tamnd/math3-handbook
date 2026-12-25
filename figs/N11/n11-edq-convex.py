"""N11, Chapter 4, fig:edq-convex. The exponent pi / omega of the corner function against the angle.

The program checks the three marked points: the square has the exponent 2, the L-shaped domain 2/3 and the slit 1/2.
"""

import math

from mhb.figlib import FULL, figure

MARKS = [(0.5, 2.0), (1.5, 2 / 3), (2.0, 0.5)]
assert all(abs(math.pi / (q * math.pi) - a) < 1e-12 for q, a in MARKS)

ALT = ("A falling curve over the angle omega from pi / 4 to 2 pi. It crosses the horizontal line with the height 1 at"
       " omega = pi. The part to the left of pi is shaded. Three points are marked on the curve: the square at (pi / "
       "2, 2), the L-shaped domain at (3 pi / 2, 2 / 3) and the slit at (2 pi, 1 / 2).")


@figure("n11-edq-convex", size=(FULL * 0.62, 2.0), aspect="auto", alt=ALT)
def draw(one):
    one.polygon([(0, 0), (1, 0), (1, 4.2), (0, 4.2)], fill="light!35", color="light!35", width=0.2, layer=0)
    one.axes(0, 2.1, 0, 4.2, xlabel=r"\omega", ylabel=r"\alpha", xticks=[0.5, 1, 1.5, 2], yticks=[1, 2, 3, 4],
             xticklabels=[r"\tfrac{\pi}{2}", r"\pi", r"\tfrac{3\pi}{2}", r"2\pi"], over=0.12)
    one.segment((0, 1), (2.1, 1), color="muted", width=0.9, dash="dashed")
    one.path([(0.25 + 1.75 * i / 100, 1 / (0.25 + 1.75 * i / 100)) for i in range(101)], color="accent", width=1.5)
    for (q, a), text in zip(MARKS, (r"\text{square}", r"\text{L-shape}", r"\text{slit}")):
        one.point((q, a), color="accent", r=2)
        one.label((q, a), text, pos="right" if q < 1 else "below" if q < 2 else "above", size="footnotesize", gap=4)
    one.label((0.5, 0.45), "H^2", pos="center", size="footnotesize")
    one.label((1.55, 2.6), r"\text{not } H^2", pos="center", size="footnotesize")
