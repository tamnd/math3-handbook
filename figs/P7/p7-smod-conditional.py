"""P7, Chapter 1, fig:smod-conditional. The law of the first cell of a table with fixed margins, for three odds ratios.

The rows have 20 patients each, and 17 successes in all. The chance of x is in proportion to
C(20, x) C(20, 17 - x) psi^x. The program checks the means 8.5, 11.2 and 12.1, the chance 0.0220 of 12 and the chance
0.0268 of 12 or more for psi = 1, and the odds ratio 4.5 of the table.
"""

from math import comb

from mhb.figlib import FULL, figure, tint


def law(psi):
    w = [comb(20, x) * comb(20, 17 - x) * psi ** x for x in range(18)]
    total = sum(w)
    return [v / total for v in w]


PSI = [1.0, 3.0, 4.5]
LAWS = [law(p) for p in PSI]
MEANS = [sum(x * p for x, p in enumerate(q)) for q in LAWS]
assert all(abs(m - v) < 0.05 for m, v in zip(MEANS, (8.5, 11.2, 12.1)))
assert abs(LAWS[0][12] - 0.0220) < 5e-5 and abs(sum(LAWS[0][12:]) - 0.0268) < 5e-5
assert abs((12 / 8) / (5 / 15) - 4.5) < 1e-12
TOP = 0.28
assert max(max(q) for q in LAWS) < TOP

ALT = ("Three bar charts of a law on the whole numbers from 0 to 17. The bar at 12 is dark. For the odds ratio 1 the law has "
       "its top at 8 and 9, and the bar at 12 is short. For 3 the top is at 11, and for 4.5 the top is at 12.")
assert abs(LAWS[0][8] - LAWS[0][9]) < 1e-12 and max(range(18), key=LAWS[0].__getitem__) in (8, 9)
assert max(range(18), key=LAWS[1].__getitem__) == 11 and max(range(18), key=LAWS[2].__getitem__) == 12


@figure("p7-smod-conditional", size=(0.95 * FULL, 1.7), panels=3, share=False, aspect="auto", alt=ALT)
def conditional(a, b, c):
    for p, q, psi in zip((a, b, c), LAWS, ("1", "3", "4.5")):
        p.axes(0, 17.7, 0, TOP, xlabel="x", ylabel="", xticks=[4, 8, 12, 16], yticks=[0.1, 0.2], zero="", over=0.015)
        for x, v in enumerate(q):
            if v > 5e-4:
                hot = x == 12
                p.polygon([(x - 0.4, 0), (x + 0.4, 0), (x + 0.4, v), (x - 0.4, v)],
                          fill=tint("accent", 0.0) if hot else tint("ink", 0.8), color="accent" if hot else "muted",
                          width=0.5)
        p.caption = f"$\\psi = {psi}$"
