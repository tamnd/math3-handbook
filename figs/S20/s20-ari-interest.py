"""S20, Chapter 2, fig:ari-interest (05-ari-uses.md).

2000 at 4 % a year for 15 years. With simple interest the amounts 2080, 2160, ..., 3200 are an arithmetic sequence
and lie on a line. With compound interest (S18) the amounts 2000 * 1.04^t bend upwards and reach 3601.89.
"""
from mhb.figlib import FULL, figure

P, r = 2000, 0.04
simple = [P + P * r * t for t in range(16)]
comp = [P * (1 + r) ** t for t in range(16)]
assert simple[1] == 2080 and simple[15] == 3200 and round(comp[15], 2) == 3601.89
assert all(round(b - a, 9) == 80 for a, b in zip(simple, simple[1:]))
U = 1000


@figure("s20-ari-interest", size=(FULL * 0.8, 2.3), aspect="auto", alt="Axes with years from 0 to 15 and amounts from 1800 to 3800. Dots for simple interest rise in a straight line from 2000 to 3200, by 80 each year. Dots for compound interest start at the same place and bend upwards to about 3602.")
def interest(c):
    c.axes(0, 15.4, 1.8, 3.8, xlabel=r"\text{year}", ylabel="", origin=(0, 1.8), zero="",
           xticks=[5, 10, 15], yticks=[2, 2.5, 3, 3.5], yticklabels=["2000", "2500", "3000", "3500"])
    for t in range(16):
        c.point((t, comp[t] / U), color="series2", r=2.0)
        c.point((t, simple[t] / U), color="series1", r=2.0)
    c.text((15.2, simple[15] / U), "simple", pos="right", size="footnotesize", color="series1")
    c.text((15.2, comp[15] / U), "compound", pos="right", size="footnotesize", color="series2")
