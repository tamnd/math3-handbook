"""S20, Chapter 10, fig:inf-oresme (03-inf-without-bound.md).

Bars of height 1/k for k = 1 to 16, of width 0.5. The groups k = 3..4, 5..8 and 9..16 are shaded in turn, and a
dashed line in each group marks the height of its last bar, 1/2^(m+1). The group sums are at least 1/2.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

W, H = 0.5, 3.0
groups = [(3, 4), (5, 8), (9, 16)]
for a, b in groups:
    assert sum(F(1, k) for k in range(a, b + 1)) > F(1, 2)
    assert (b - a + 1) * F(1, b) == F(1, 2)


@figure("s20-inf-oresme", size=(FULL * 0.9, 1.9), aspect="auto", alt="Sixteen bars with heights 1, one half, one third and so on to one sixteenth. The bars 3 and 4 form a shaded group, then the bars 5 to 8, then 9 to 16, shaded lighter and darker in turn. In each group a dashed line at the height of its last bar shows that the group adds at least one half.")
def oresme(c):
    c.axes(0, 16 * W + 0.2, 0, H * 1.05, xlabel="k", ylabel="", xticks=[(k - 0.5) * W for k in (1, 2, 4, 8, 16)],
           xticklabels=["1", "2", "4", "8", "16"], yticks=[H, H / 2], yticklabels=["1", r"\frac12"])
    shade = {}
    for i, (a, b) in enumerate(groups):
        for k in range(a, b + 1):
            shade[k] = 0.35 if i % 2 == 0 else 0.6
    for k in range(1, 17):
        x0, x1 = (k - 1) * W, k * W
        c.region([(x0, 0), (x1, 0), (x1, H / k), (x0, H / k)], color="accent" if k in shade else "muted",
                 k=shade.get(k, 0.7), edge="ink")
    labels = [r"\ge \tfrac12"] * 3
    for (a, b), lab in zip(groups, labels):
        x0, x1 = (a - 1) * W, b * W
        c.segment((x0, H / b), (x1, H / b), color="ink", dash="dashed")
        c.label(((x0 + x1) / 2, H / a), lab, pos="above", size="footnotesize")
