"""S18, Chapter 5, fig:cmpd-inflation (05-cmpd-depreciation.md).

The value of 100 with prices rising 3 % a year: 100 * 1.03^(-t) for t = 0..30. One unit of height stands for 10.
"""
from mhb.figlib import FULL, figure

U = 10
V = [100 * 1.03 ** -t for t in range(31)]
assert [round(V[t], 1) for t in (10, 20, 30)] == [74.4, 55.4, 41.2]


@figure("s18-cmpd-inflation", size=(FULL * 0.85, 2.6), alt="Points for the value of 100 in goods of today fall from 100 at year 0 in a gentle curve to 74.4 at year 10, 55.4 at year 20 and 41.2 at year 30.")
def inflation(c):
    c.axes(0, 31, 0, 10.6, xlabel="t", ylabel="", xticks=[10, 20, 30], yticks=[2, 4, 6, 8, 10],
           yticklabels=["20", "40", "60", "80", "100"])
    c.points([(t, V[t] / U) for t in range(31)], color="series1")
    for t in (10, 20, 30):
        c.segment((t, 0), (t, V[t] / U), color="light", dash="dotted")
        c.label((t, V[t] / U), f"{V[t]:.1f}", pos="above right", size="footnotesize")
