"""S13, Chapter 6, fig:smp-funnel. A population of 10 values with the mean 9. For each sample size n, a bar from
the mean of the n smallest values to the mean of the n largest: every sample of n members has its mean on this
bar, and the bars get shorter as n grows."""

from mhb.figlib import FULL, figure, tint
from _s13 import axis, mean, nf
from smp_data import SMALL, narrow


@figure("s13-smp-funnel", size=(FULL, 2.6), alt="Ten horizontal bars above a scale from 0 to 20, one for each sample size n from 1 at the top to 10 at the bottom. The bar for n = 1 runs from 2 to 19, the bar for n = 2 from 2.5 to 17, and so on; the bars get shorter, and the bar for n = 10 is a single point at 9. A dashed line at 9, the mean of the population, runs through all the bars.")
def funnel(c):
    bars = narrow(SMALL)
    assert mean(SMALL) == 9 and bars[-1] == (9, 9)
    assert all(a1 <= a2 and b2 <= b1 for (a1, b1), (a2, b2) in zip(bars, bars[1:]))
    X = axis(c, 0, 20, ux=0.2, step=1, every=2, at=(1.0, 0.0), name="mean of a sample")
    dy = 0.22
    for n, (lo, hi) in enumerate(bars, start=1):
        y = 0.3 + (len(bars) - n) * dy
        if hi > lo:
            c.polygon([(X(lo), y - 0.06), (X(hi), y - 0.06), (X(hi), y + 0.06), (X(lo), y + 0.06)],
                      fill=tint("accent", 0.6), color="ink", width=0.5)
        else:
            c.point((X(lo), y), color="accent", r=2.0)
        c.text((0.9, y), f"$n = {n}$", pos="left", size="scriptsize")
    c.path([(X(9), 0.0), (X(9), 0.3 + 9.5 * dy)], color="accent", width=0.7, dash="dashed")
    c.text((X(9), 0.3 + 9.5 * dy), f"mean of the population ${nf(9)}$", pos="above", size="scriptsize", gap=1.5)
