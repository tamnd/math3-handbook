"""S22, Chapter 10, fig:tst-duality (04-tst-mean.md).

64 loaves with the mean 498.6 g and the SD 5.2 g: SE = 0.65 and the 95% interval is 497.33 to 499.87. Three
claimed means: 500 (z = -2.15, two-sided p = 0.031, outside, rejected), 499 (z = -0.62, p = 0.54, inside) and
497.5 (z = 1.69, p = 0.09, inside). A value is rejected at 5% exactly when it is outside the interval.
"""
from mhb.figlib import FULL, figure
from s22_infer_draw import Phi

XB, S, N = 498.6, 5.2, 64
SE = S / N ** 0.5
LO, HI = XB - 1.96 * SE, XB + 1.96 * SE
assert round(SE, 2) == 0.65 and (round(LO, 2), round(HI, 2)) == (497.33, 499.87)
MU = [500.0, 499.0, 497.5]
Z = [(XB - m) / SE for m in MU]
P = [2 * (1 - Phi(abs(z))) for z in Z]
assert [round(p, 2) for p in P] == [0.03, 0.54, 0.09]
for m, p in zip(MU, P):
    assert (p < 0.05) == (not LO <= m <= HI)


@figure("s22-tst-duality", size=(FULL, 1.6), aspect="auto", alt="A scale from 496.5 to 501 grams. A horizontal bar shows the 95% interval from 497.33 to 499.87 with a dot at 498.6. Three claimed means are marked below it: 497.5 with p = 0.09 and 499 with p = 0.54, both inside the bar, and 500 with p = 0.03, outside the bar on the right.")
def duality(c):
    c.axes(496.5, 501, 0, 2.2, xticks=[497, 498, 499, 500, 501], yticks=(), xlabel=r"\text{mean weight (g)}", ylabel="",
           origin=(496.5, 0), zero="", over=0.1)
    c.segment((LO, 1.5), (HI, 1.5), color="accent", width=1.6)
    for x in (LO, HI):
        c.segment((x, 1.38), (x, 1.62), color="accent", width=1.0)
    c.point((XB, 1.5), color="ink", r=2.0)
    for m, p in zip(MU, P):
        c.segment((m, 0), (m, 0.8), color="muted", dash="dashed")
        c.text((m, 0.8), f"p = {p:.2f}", pos="above", size="footnotesize")
