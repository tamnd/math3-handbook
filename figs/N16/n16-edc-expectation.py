"""N16, Chapter 10, fig:edc-expectation. A function on the square and its conditional expectation.

The function is f(x, y) = y^2 + x y on the lines x = 0.1, 0.3, 0.5, 0.7, 0.9. The distance of a curve from its line
is 0.085 f. Right, the same with the mean 1/3 + x/2. The program asserts the mean by a midpoint sum.
"""

from mhb.figlib import FULL, figure, tint

XS = [0.1, 0.3, 0.5, 0.7, 0.9]
K = 0.085


def f(x, y):
    return y * y + x * y


for x in XS:
    m = sum(f(x, (j + 0.5) / 2000) for j in range(2000)) / 2000
    assert abs(m - (1 / 3 + x / 2)) < 1e-6
assert K * f(0.9, 1) < 0.2

ALT = ("Two unit squares with the same five vertical lines. Left, a curve beside each line bends away from it toward"
       " the top, and the space between is shaded. Right, the shaded strip beside each line has one width, and the "
       "width grows with x.")


@figure("n16-edc-expectation", size=(FULL * 0.95, 2.4), panels=2, share=False, alt=ALT)
def expectation(left, right):
    for p, g in ((left, f), (right, lambda x, y: 1 / 3 + x / 2)):
        for x in XS:
            c = [(x + K * g(x, j / 40), j / 40) for j in range(41)]
            p.polygon([(x, 0)] + c + [(x, 1)], fill=tint("accent", 0.8), color=None)
            p.polyline(c, color="accent", width=0.9)
            p.segment((x, 0), (x, 1), color="ink", width=0.5)
        p.polygon([(0, 0), (1.09, 0), (1.09, 1), (0, 1)], color="muted", width=0.4)
        p.label((0, 0.5), "y", pos="left", size="footnotesize", gap=4)
        p.label((0.5, 0), "x", pos="below", size="footnotesize", gap=4)
    left.label((0.5, 1), "f", pos="above", size="footnotesize", gap=4)
    right.label((0.5, 1), r"\mathbb{E}[f \mid \mathcal{Y}]", pos="above", size="footnotesize", gap=4)
