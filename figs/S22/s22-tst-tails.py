"""S22, Chapter 10, fig:tst-tails (03-tst-proportion.md).

The standard normal curve with the observed z = 2.2. One-sided p-value: the area to the right of 2.2, about 0.014.
Two-sided p-value: the areas beyond -2.2 and 2.2, about 0.028.
"""
from mhb.figlib import FULL, figure
from s22_infer_draw import Phi, curve_area, npdf

Z = 2.2
ONE = 1 - Phi(Z)
assert round(ONE, 3) == 0.014 and round(2 * ONE, 3) == 0.028


@figure("s22-tst-tails", size=(FULL, 1.7), panels=2, share=True, aspect="auto", alt="Two copies of the standard normal curve from -3.5 to 3.5. Left, one-sided: the area to the right of z = 2.2 is shaded and labelled 0.014. Right, two-sided: the areas to the left of -2.2 and to the right of 2.2 are shaded, each labelled 0.014, with the total 0.028.")
def tails(a, b):
    for k, two in ((a, False), (b, True)):
        ticks = [-Z, 0, Z] if two else [0, Z]
        k.axes(-3.5, 3.5, 0, 0.45, xticks=ticks, xticklabels=[f"{t:g}" for t in ticks], yticks=(), xlabel="z",
               ylabel="", origin=(-3.5, 0), zero="", over=0.03)
        curve_area(k, npdf, Z, 3.5, k=0.3)
        if two:
            curve_area(k, npdf, -3.5, -Z, k=0.3)
        k.function(npdf, -3.5, 3.5, n=200, color="ink", width=0.9)
        k.label((2.9, 0.1), "0.014", pos="above", size="footnotesize", math=False)
        if two:
            k.label((-2.9, 0.1), "0.014", pos="above", size="footnotesize", math=False)
        k.caption = "two-sided, p = 0.028" if two else "one-sided, p = 0.014"
