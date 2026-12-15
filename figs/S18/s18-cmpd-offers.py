"""S18, Chapter 5, fig:cmpd-offers (03-cmpd-effective.md).

Nominal and effective rates of three banks: A 6 % monthly, B 6.1 % yearly, C 6.05 % quarterly.
The axis starts at 5.9 %; one unit of height stands for 0.05 percentage points.
"""
from mhb.figlib import FULL, figure

U = 0.05
banks = [("A", 6.0, 1.005 ** 12 - 1), ("B", 6.1, 0.061), ("C", 6.05, (1 + 0.0605 / 4) ** 4 - 1)]
eff = [100 * i for _, _, i in banks]
assert [round(e, 3) for e in eff] == [6.168, 6.1, 6.189]
assert eff[2] > eff[0] > eff[1]


@figure("s18-cmpd-offers", size=(FULL * 0.9, 2.6), alt="Three pairs of bars for banks A, B and C, on an axis that starts at 5.9 percent. Bank A: nominal 6, effective 6.168. Bank B: nominal 6.1, effective 6.1. Bank C: nominal 6.05, effective 6.189, the highest dark bar.")
def offers(c):
    c.axes(0, 9, 0, 6.6, xlabel="", ylabel=r"\%", xticks=[1.5, 4.5, 7.5],
           xticklabels=[r"\text{A}", r"\text{B}", r"\text{C}"], yticks=[0, 2, 4, 6],
           yticklabels=["5.9", "6.0", "6.1", "6.2"], zero="")
    for k, (name, nom, i) in enumerate(banks):
        x = 1.5 + 3 * k
        for dx, v, col, kk in [(-0.55, nom, "series2", 0.8), (0.55, 100 * i, "series1", 0.35)]:
            h = (v - 5.9) / U
            c.region([(x + dx - 0.45, 0), (x + dx + 0.45, 0), (x + dx + 0.45, h), (x + dx - 0.45, h)], color=col, k=kk, edge=col)
            c.label((x + dx, h), f"{v:.3f}".rstrip("0").rstrip("."), pos="above", size="scriptsize")
