"""F8, Chapter 10, fig:morr-dimension. Two models with bases of three elements and the map between the bases.

The model behind the picture is the vector space F_2^3 inside a larger space: the program checks that the two bases of
F_2^3 that it uses are bases, and that the linear map between them is a bijection of all 8 vectors.
"""

from itertools import product

from mhb.figlib import FULL, figure, tint


def span(vs):
    return {tuple(sum(s * v[i] for s, v in zip(ss, vs)) % 2 for i in range(3)) for ss in product((0, 1), repeat=3)}


B = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
C = [(1, 1, 0), (0, 1, 1), (1, 1, 1)]
assert len(span(B)) == 8 == len(span(C))
image = {tuple(sum(s * v[i] for s, v in zip(ss, C)) % 2 for i in range(3)) for ss in product((0, 1), repeat=3)}
assert len(image) == 8

BASE = [1.75, 1.15, 0.55]
REST = [(0.45, 1.9), (0.5, 1.3), (0.95, 1.55), (0.4, 0.75), (0.95, 0.95), (0.85, 0.4)]

ALT = ("Two tall boxes with round corners named M and N. Each holds three large dots in a column, the basis, named b1, b2, b3 on the left "
       "and c1, c2, c3 on the right, and six small hollow dots. Three arrows go from the dots b to the dots c.")


@figure("f8-morr-dimension", size=(FULL * 0.8, 2.0), alt=ALT)
def dimension(c):
    left, right = 0.0, 3.6
    for x0 in (left, right):
        c.rounded_rect(x0, 0, x0 + 2.0, 2.3, 0.3, fill=tint("accent", 0.9), color="ink", width=0.8)
    c.label((left + 1.0, 2.3), r"\mathfrak{M}", pos="above")
    c.label((right + 1.0, 2.3), r"\mathfrak{N}", pos="above")
    for x, y in REST:
        c.point((left + x, y), r=1.7, color="muted", hollow=True)
        c.point((right + 2.0 - x, y), r=1.7, color="muted", hollow=True)
    for k, y in enumerate(BASE, 1):
        s, t = (left + 1.55, y), (right + 0.45, y)
        c.arrow((s[0] + 0.12, y), (t[0] - 0.12, y), color="accent", width=0.9)
        c.point(s, r=2.6, color="accent")
        c.point(t, r=2.6, color="accent")
        c.label(s, f"b_{k}", pos="below", size="footnotesize", gap=3)
        c.label(t, f"c_{k}", pos="below", size="footnotesize", gap=3)
