"""S20, Chapter 10, fig:inf-squares (05-inf-compare.md).

For k = 2 to 10, a light bar of height 1/(k(k - 1)) and inside it a dark bar of height 1/k^2, each 0.6 wide. Height
is drawn 6 units per unit. The light bars add up to 1 - 1/10 < 1.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

W, SY = 0.6, 6.0
ks = range(2, 11)
assert all(F(1, k * k) < F(1, k * (k - 1)) for k in ks)
assert sum(F(1, k * (k - 1)) for k in ks) == 1 - F(1, 10)


@figure("s20-inf-squares", size=(FULL * 0.8, 1.9), aspect="auto", alt="Nine pairs of bars for k from 2 to 10. Each light bar has height one over k times k minus 1, and each dark bar inside it has the smaller height one over k squared. The first light bar is one half high and the first dark bar one quarter.")
def squares(c):
    c.axes(0.2, 10 * W + 0.4, 0, 0.55 * SY, xlabel="k", ylabel="", xticks=[(k - 1) * W for k in (2, 4, 6, 8, 10)],
           xticklabels=["2", "4", "6", "8", "10"], yticks=[0.25 * SY, 0.5 * SY], yticklabels=[r"\frac14", r"\frac12"],
           origin=(0.2, 0))
    for k in ks:
        x0, x1 = (k - 1) * W - W / 2 + 0.05, (k - 1) * W + W / 2 - 0.05
        hi, lo = SY / (k * (k - 1)), SY / (k * k)
        c.region([(x0, 0), (x1, 0), (x1, hi), (x0, hi)], color="accent", k=0.85, edge="ink")
        c.region([(x0 + 0.06, 0), (x1 - 0.06, 0), (x1 - 0.06, lo), (x0 + 0.06, lo)], color="accent", k=0.3)
    c.label((1 * W + W / 2, SY / 2), r"\frac{1}{k(k-1)}", pos="right", size="footnotesize")
    c.label((2 * W + W / 2, SY / 9), r"\frac{1}{k^2}", pos="above right", size="footnotesize", color="accent")
