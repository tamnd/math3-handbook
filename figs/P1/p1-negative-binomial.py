"""P1, Chapter 5, fig:dl-negative-binomial. The negative binomial law NegBin(r, 0.4) for r = 1, 3 and 6.

P(N = n) = C(n-1, r-1) 0.4^r 0.6^{n-r} for n >= r, drawn as bars for n up to 30, with a dashed line at the mean r / 0.4.
The program checks the sums (up to a small tail) and the means.
"""

from math import comb

from mhb.figlib import FULL, figure, style, tint

P = 0.4
M = 30


def negbin(r):
    return {n: comb(n - 1, r - 1) * P ** r * (1 - P) ** (n - r) for n in range(r, 400)}


LAWS = {r: negbin(r) for r in (1, 3, 6)}
for r, law in LAWS.items():
    assert abs(sum(law.values()) - 1) < 1e-12
    assert abs(sum(n * q for n, q in law.items()) - r / P) < 1e-9

ALT = ("Three bar charts over 1 to 30. For r = 1 the bars fall from 0.4 at n = 1. For r = 3 they rise to a peak "
       "near 6 and then fall. For r = 6 they form a lower and wider hump near 13. A dashed vertical line marks "
       "the mean 2.5, 7.5 and 15.")

H = 4.0


@figure("p1-negative-binomial", size=(FULL, 1.8), panels=3, share=True, aspect="auto", alt=ALT)
def negb(a, b, c):
    for pan, r in zip((a, b, c), (1, 3, 6)):
        law = LAWS[r]
        for n in range(r, M + 1):
            h = law[n] * H
            pan.polygon([(n - 0.4, 0), (n + 0.4, 0), (n + 0.4, h), (n - 0.4, h)], fill=tint("accent", 0.55),
                        color="ink", width=style.GRID)
        pan.axes(0, M + 0.6, 0, 0.42 * H, xlabel="n", ylabel="", xticks=[1, 10, 20, 30],
                 yticks=[0.2 * H, 0.4 * H], yticklabels=["0.2", "0.4"], zero="")
        m = r / P
        pan.segment((m, 0), (m, 0.42 * H), color="muted", width=style.VECTOR, dash="dashed")
        pan.caption = rf"$r = {r}$"
