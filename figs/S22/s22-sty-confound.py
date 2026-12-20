"""S22, Chapter 1, fig:sty-confound (invented data).

Two groups of 500 people. Among the coffee drinkers 60% smoke, among the others 20%. In both groups 12% of the
smokers and 4% of the non-smokers get the illness. Each bar has the width of the share of its part and the height
of the rate in that part, so the shaded area is the rate of the whole group: 8.8% and 5.6%.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

from s22_sty_draw import bar

RATE = {"smoke": F(12, 100), "no": F(4, 100)}
SHARE = {"coffee": F(60, 100), "other": F(20, 100)}


def overall(a):
    return a * RATE["smoke"] + (1 - a) * RATE["no"]


assert overall(SHARE["coffee"]) == F(88, 1000) and overall(SHARE["other"]) == F(56, 1000)
# The counts of the text: 500 in each group.
assert 500 * overall(SHARE["coffee"]) == 44 and 500 * overall(SHARE["other"]) == 28
assert overall(SHARE["coffee"]) - overall(SHARE["other"]) == (SHARE["coffee"] - SHARE["other"]) * (RATE["smoke"] - RATE["no"])


@figure("s22-sty-confound", size=(FULL, 1.9), panels=2, aspect="auto", alt="Two panels with bars on a scale from 0 to 12 percent. Left, the coffee drinkers: a bar of width 0.6 and height 12 for the smokers and a bar of width 0.4 and height 4 for the others; a dashed line at 8.8 percent. Right, the others: a bar of width 0.2 and height 12 for the smokers and a bar of width 0.8 and height 4; a dashed line at 5.6 percent.")
def confound(a, b):
    for c, key, cap in ((a, "coffee", "coffee drinkers"), (b, "other", "others")):
        s = float(SHARE[key])
        sx = 4.0   # width of a panel
        bar(c, 0, s * sx, 12, k=0.6)
        bar(c, s * sx, sx, 4, k=0.85)
        m = float(overall(SHARE[key]) * 100)
        c.helper((0, m), (sx, m))
        c.label((sx, m), rf"{m:g}\%", pos="right", size="footnotesize")
        c.text((s * sx / 2, 12), "smoke", pos="above", size="footnotesize")
        c.text(((1 + s) * sx / 2, 4), "do not", pos="above", size="footnotesize", halo=True)
        for y in (0, 4, 8, 12):
            c.tick((0, y), (1, 0))
            c.label((0, y), f"{y}", pos="left", size="footnotesize", gap=2)
        c.segment((0, 0), (0, 13), width=0.5)
        c.label((s * sx / 2, 0), f"{s:g}", pos="below", size="footnotesize")
        c.label(((1 + s) * sx / 2, 0), f"{1 - s:g}", pos="below", size="footnotesize")
        c.caption = cap
