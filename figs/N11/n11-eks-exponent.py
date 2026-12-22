"""N11, Chapter 10, fig:eks-exponent. The exponents p for which |x|^g - 1 is in W^{2,p}(B_1), dimension 3.

The limit is p(b) = 3 / (2 - g) with g = 1 - 2/(1 + b), so p(b) = 3 (1 + b)/(3 + b). It is below 3 for every b.
"""

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

N = 3


def limit(b):
    g = 1 - (N - 1) / (1 + b)
    return N / (2 - g)


BS = [1 + 0.1 * i for i in range(291)]
assert all(abs(limit(b) - 3 * (1 + b) / (3 + b)) < 1e-12 and 1.5 <= limit(b) < 3 for b in BS)
assert abs(limit(4) - 15 / 7) < 1e-12 and abs(limit(9) - 2.5) < 1e-12

ALT = ("A graph over b from 1 to 30. A curve rises from 1.5 toward the dashed horizontal line p = 3 and stays below it. "
       "The region below the curve is shaded. Two points are marked: b = 4 and b = 9.")


@figure("n11-eks-exponent", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def draw(c):
    c.path([(1, 1)] + [(b, limit(b)) for b in BS] + [(30, 1)], color=None, closed=True, fill=tint("accent", 0.85), layer=0)
    c.axes(0, 31.5, 1, 3.2, xlabel="b", ylabel="p", origin=(0, 1), xticks=[1, 4, 9, 20, 30], yticks=[1, 1.5, 2, 2.5, 3], over=0.15)
    c.segment((0, 3), (30, 3), color="ink", width=1.0, dash="dashed")
    c.path([(b, limit(b)) for b in BS], color="accent", width=1.4)
    c.label((24, 3), "p = n", pos="above", size="footnotesize")
    for b in (4, 9):
        c.segment((b, 1), (b, limit(b)), color="muted", width=0.6, dash="dashed")
        c.point((b, limit(b)), color="ink")
    c.label((19, 1.75), "u \\in W^{2,p}(B_1)", pos="center", size="footnotesize")
