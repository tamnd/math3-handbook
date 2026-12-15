"""P1, Chapter 8, fig:ce-total-variance. The variance of all heights is the mean variance inside the soils plus
the variance of the soil means.

Twelve plants, four in each of three soils: A 2, 3, 3, 4; B 4, 5, 7, 8; C 6, 8, 10, 12. Panel (a): the heights by
soil, the mean of each soil (short lines, colour) and the mean 6 of all plants (dashed). Panel (b): a bar of height
26/3, the variance of all heights, beside a stacked bar of 8/3 (the mean of the variances inside the soils) and 6
(the variance of the soil means). The program computes the three numbers exactly and checks 26/3 = 8/3 + 6.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style, tint

SOILS = {"A": [2, 3, 3, 4], "B": [4, 5, 7, 8], "C": [6, 8, 10, 12]}
ALL = [h for v in SOILS.values() for h in v]


def mean(v):
    return Fr(sum(v), len(v))


def var(v):
    m = mean(v)
    return sum((Fr(h) - m) ** 2 for h in v) / len(v)


TOTAL = var(ALL)
WITHIN = mean([var(v) for v in SOILS.values()])
BETWEEN = var([mean(v) for v in SOILS.values()])
assert mean(ALL) == 6 and TOTAL == Fr(26, 3) and WITHIN == Fr(8, 3) and BETWEEN == 6
assert TOTAL == WITHIN + BETWEEN

ALT = ("Two panels. (a) Three columns of dots for the soils A, B, C, rising from about 3 to about 9, each with a "
       "short coloured line at its mean, 3, 6 and 9, and a dashed line across at 6. (b) A light bar of height 26/3 "
       "labelled total, beside a bar of the same height split into 8/3 at the bottom, labelled within, and 6 on top, "
       "labelled between.")


@figure("p1-total-variance", size=(FULL, 2.4), panels=2, share=False, ratios=(1.3, 1), aspect="auto", alt=ALT)
def total(a, b):
    a.axes(0, 3.8, 0, 13, xlabel="", ylabel="", xticks=[1, 2, 3], yticks=[2, 4, 6, 8, 10, 12],
           xticklabels=["A", "B", "C"])
    a.segment((0, 6), (3.8, 6), color="muted", width=style.VECTOR, dash="dashed")
    a.label((3.8, 6), r"\text{mean } 6", pos="above left", size="scriptsize", color="muted")
    for i, v in enumerate(SOILS.values(), start=1):
        seen = {}
        for h in v:
            k = seen.get(h, 0)
            seen[h] = k + 1
            a.point((i - 0.08 + 0.16 * k if v.count(h) > 1 else i, h), color="ink", r=1.8)
        m = float(mean(v))
        a.segment((i - 0.3, m), (i + 0.3, m), color="accent", width=style.CURVE)
    a.caption = "heights by soil"
    b.axes(0, 3, 0, 10, xlabel="", ylabel="", xticks=(), yticks=[2, 4, 6, 8])
    t, w = float(TOTAL), float(WITHIN)
    b.polygon([(0.4, 0), (1.2, 0), (1.2, t), (0.4, t)], fill=tint("accent", 0.85), color="accent", width=0.5)
    b.polygon([(1.8, 0), (2.6, 0), (2.6, w), (1.8, w)], fill=tint("accent", 0.4), color="accent", width=0.5)
    b.polygon([(1.8, w), (2.6, w), (2.6, t), (1.8, t)], fill=tint("accent", 0.7), color="accent", width=0.5)
    b.label((0.8, t / 2), r"\tfrac{26}{3}", pos="center", size="footnotesize")
    b.label((2.2, w / 2), r"\tfrac83", pos="center", size="footnotesize")
    b.label((2.2, (w + t) / 2), "6", pos="center", size="footnotesize")
    b.text((0.8, t), "total", pos="above", size="scriptsize")
    b.text((2.2, t), "within + between", pos="above", size="scriptsize")
    b.caption = "variances"
