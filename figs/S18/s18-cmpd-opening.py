"""S18, Chapter 5, fig:cmpd-opening (index.md).

1000 for one year. (a) Bank A: flat at 1000, then 1120 at month 12. Bank B: 1000 * 1.01^k after month k.
(b) Bars of the interest: 120 and 126.83. In (a) one unit of height stands for 10 above 1000.
"""
from mhb.figlib import FULL, figure

U = 10
B = [1000 * 1.01 ** k for k in range(13)]
assert round(B[12], 2) == 1126.83 and round(B[12] - 1000, 2) == 126.83


@figure("s18-cmpd-opening", size=(FULL, 2.6), panels=2, alt="Left: the amount at two banks during 12 months. Bank A stays at 1000 and jumps to 1120 at month 12. Bank B climbs in 12 small steps that grow, and ends at 1126.83. Right: two bars of the interest, 120 for bank A and 126.83 for bank B.")
def opening(a, b):
    a.axes(0, 12.6, 0, 13.6, xlabel=r"\text{month}", ylabel="", xticks=[3, 6, 9, 12], yticks=[0, 4, 8, 12],
           yticklabels=["1000", "1040", "1080", "1120"], zero="")
    a.path([(0, 0), (12, 0), (12, 12)], color="series2")
    stairs = []
    for k in range(12):
        stairs += [(k, (B[k] - 1000) / U), (k + 1, (B[k] - 1000) / U)]
    stairs.append((12, (B[12] - 1000) / U))
    a.path(stairs, color="series1")
    a.label((12, 12), r"\text{A}", pos="right", color="series2")
    a.label((12, (B[12] - 1000) / U), r"\text{B}", pos="above", color="series1")
    a.caption = "the amount"
    b.axes(0, 3.6, 0, 14.5, xlabel="", ylabel="", xticks=[1.1, 2.5], xticklabels=[r"\text{A}", r"\text{B}"], yticks=[4, 8, 12],
           yticklabels=["40", "80", "120"])
    for x, v, col in [(1.1, 120, "series2"), (2.5, B[12] - 1000, "series1")]:
        h = v / U
        b.region([(x - 0.45, 0), (x + 0.45, 0), (x + 0.45, h), (x - 0.45, h)], color=col, k=0.6, edge=col)
        b.label((x, h), f"{v:.2f}".replace(".00", ""), pos="above", size="footnotesize")
    b.caption = "the interest"
