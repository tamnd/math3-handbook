"""S20, Chapter 5, fig:gsm-split (04-gsm-loans.md).

A loan of 200 000 at 4 % a year, paid back with 25 yearly payments P = 200000 * 0.04 / (1 - 1.04^-25) = 12 802.39.
The repayment table is computed row by row: the interest is 4 % of the debt, the rest of P pays back the debt.
Each payment is a bar: the dark lower part is the interest, the light upper part pays back the debt. The light
parts are 4802.39 * 1.04^(k-1) (Proposition gsm-principal) and the last one is about 12 310.
"""
from mhb.figlib import FULL, figure

L, i, n = 200000, 0.04, 25
P = L * i / (1 - (1 + i) ** -n)
debt, inter, back = L, [], []
for k in range(n):
    inter.append(debt * i)
    back.append(P - debt * i)
    debt -= back[-1]
assert round(P, 2) == 12802.39 and abs(debt) < 1e-6 and round(back[0], 2) == 4802.39
assert all(abs(back[k] - back[0] * (1 + i) ** k) < 1e-6 for k in range(n)) and round(back[-1], -1) == 12310
U = 1000


@figure("s20-gsm-split", size=(FULL * 0.9, 2.2), aspect="auto", alt="Twenty-five bars of equal height, 12 802.39, one for each year. The dark lower part, the interest, starts at 8000 and gets smaller each year. The light upper part, which pays back the debt, starts at about 4800 and grows to about 12 310 in the last year.")
def split(c):
    c.axes(0, 25.6, 0, 14.6, xlabel=r"\text{year}", ylabel="", xticks=[1, 5, 10, 15, 20, 25],
           yticks=[4, 8, 12], yticklabels=["4000", "8000", "12\\,000"])
    p = P / U
    for k in range(1, n + 1):
        a = inter[k - 1] / U
        c.region([(k - 0.35, 0), (k + 0.35, 0), (k + 0.35, a), (k - 0.35, a)], color="accent", k=0.4, edge="ink",
                 width=0.4)
        c.region([(k - 0.35, a), (k + 0.35, a), (k + 0.35, p), (k - 0.35, p)], color="accent", k=0.88,
                 edge="ink", width=0.4)
    c.text((8, 14.0), "dark: interest", size="scriptsize")
    c.text((17, 14.0), "light: pays back the debt", size="scriptsize")
