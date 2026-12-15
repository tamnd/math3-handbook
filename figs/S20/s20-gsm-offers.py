"""S20, Chapter 5, fig:gsm-offers (05-gsm-how-long.md).

Offer B is 5000 now and 4700 at the end of each of 3 years. Its present value at the yearly rate r is
V(r) = 5000 + 4700 (1 - (1 + r)^-3) / r, with V(0) = 5000 + 3 * 4700 = 19 100. V falls as r grows. The dashed line is
offer A, 18 000 now. Bisection finds the crossing at r = 4.17 %; V(5 %) = 17 799.27 and V(3 %) = 18 294.47.
"""
from mhb.figlib import FULL, figure


def V(r):
    return 5000 + (4700 * 3 if r == 0 else 4700 * (1 - (1 + r) ** -3) / r)


lo, hi = 0.01, 0.10
for _ in range(60):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if V(mid) > 18000 else (lo, mid)
assert round(lo * 100, 2) == 4.17 and round(V(0.05), 2) == 17799.27 and round(V(0.03), 2) == 18294.47
assert V(0) == 19100 and all(V(k / 100) > V((k + 1) / 100) for k in range(10))
U = 1000


@figure("s20-gsm-offers", size=(FULL * 0.9, 2.2), aspect="auto", alt="Axes with the rate from 0 to 10 % and the value from 16 000 to 19 500. A curve falls from 19 100 at 0 % to about 16 688 at 10 %. A dashed horizontal line at 18 000 is offer A. The curve crosses it at about 4.17 %, marked with a dot. Left of the crossing offer B is worth more, right of it offer A is worth more.")
def offers(c):
    c.axes(0, 10.3, 16, 19.6, xlabel=r"r\ (\%)", ylabel="", origin=(0, 16), zero="",
           xticks=[0, 2, 4, 6, 8, 10], yticks=[16.5, 17, 17.5, 18, 18.5, 19],
           yticklabels=["16\\,500", "17\\,000", "17\\,500", "18\\,000", "18\\,500", "19\\,000"])
    c.path([(0, 18), (10.3, 18)], color="muted", dash="dashed", width=0.8)
    c.path([(k / 20, V(k / 2000) / U) for k in range(201)], color="accent", width=1.4)
    c.point((lo * 100, 18), color="accent", r=2.0)
    c.label((lo * 100, 18), r"4.17\,\%", pos="below left", size="footnotesize")
    c.text((1.8, 17.6), "B is worth more", size="scriptsize")
    c.text((7.4, 18.4), "A is worth more", size="scriptsize")
    c.text((10.3, 18), "offer A", pos="above left", size="scriptsize", color="muted")
    c.text((9.6, V(0.096) / U), "offer B", pos="below", size="scriptsize", color="accent")
