"""S20, Chapter 3, fig:gau-parabola (03-gau-arith-series.md).

The sums S_n = 20n - n^2 of the sequence 19, 17, 15, ... for n = 1..21, as dots on the parabola y = 20x - x^2
(drawn thin). The largest sum S_10 = 100 and S_20 = 0 are labelled.
"""
from mhb.figlib import FULL, figure

seq = [19 - 2 * k for k in range(21)]
S = [sum(seq[:n]) for n in range(1, 22)]
assert S == [20 * n - n * n for n in range(1, 22)] and max(S) == S[9] == 100 and S[19] == 0 and S[20] == -21


@figure("s20-gau-parabola", size=(FULL * 0.85, 2.4), aspect="auto", alt="Dots for the sums S_n for n from 1 to 21 on a thin parabola. They rise from 19 to the top value 100 at n equal to 10, fall back to 0 at n equal to 20, and reach minus 21 at n equal to 21.")
def parabola(c):
    c.axes(0, 22, -25, 110, xlabel="n", ylabel="S_n", xticks=[5, 10, 15, 20], yticks=[-20, 20, 40, 60, 80, 100],
           halo=True)   # the parabola runs through the tick label 20
    c.function(lambda x: 20 * x - x * x, 0, 21.3, color="muted", width=0.5)
    for n, s in enumerate(S, start=1):
        c.point((n, s), color="accent", r=2.0)
    c.label((10, 100), "S_{10} = 100", pos="above", size="footnotesize")
    c.label((20, 0), "S_{20} = 0", pos="above right", size="footnotesize")
