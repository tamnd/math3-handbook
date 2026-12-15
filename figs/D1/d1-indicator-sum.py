"""D1, Chapter 15, fig:indicator-sum. A count as a sum of indicators.

One outcome of ten coin tosses, written as a row of letters H and T, and under it the row of the values of the ten
indicators of the events "toss i shows heads". The method: the program takes the outcome HTHHTHTHHT, computes the
indicators, and checks that their sum equals the number of heads, 6; it also checks the identity at all 1024 outcomes.
"""

from itertools import product

from mhb.figlib import WIDE, figure, style, tint

OUTCOME = "HTHHTHTHHT"
IND = [1 if t == "H" else 0 for t in OUTCOME]
assert sum(IND) == OUTCOME.count("H") == 6
for w in product("HT", repeat=10):
    assert sum(1 for t in w if t == "H") == sum(1 if t == "H" else 0 for t in w)

S = 0.36

ALT = ("Two rows of ten cells. The top row shows the tosses H, T, H, H, T, H, T, H, H, T. The bottom row shows the "
       "values 1, 0, 1, 1, 0, 1, 0, 1, 1, 0 of the indicators of heads, with the cells of value 1 shaded. At the right, "
       "the sum of the bottom row is 6, the number of heads.")


@figure("d1-indicator-sum", size=(WIDE, 1.3), alt=ALT)
def indicators(c):
    for i, (t, v) in enumerate(zip(OUTCOME, IND)):
        x = i * S
        c.polygon([(x, S), (x + S, S), (x + S, 2 * S), (x, 2 * S)], color="ink", width=style.AXIS)
        c.label((x + S / 2, 1.5 * S), t, pos="center", size="small")
        fill = tint("accent", 0.55) if v else None
        c.polygon([(x, 0), (x + S, 0), (x + S, S), (x, S)], fill=fill, color="ink", width=style.AXIS)
        c.label((x + S / 2, 0.5 * S), str(v), pos="center", size="small")
        c.label((x + S / 2, 2 * S), str(i + 1), pos="above", size="tiny", color="muted", gap=1.5)
    c.text((-0.1, 1.5 * S), "toss", pos="left", size="footnotesize")
    c.label((-0.1, 0.5 * S), r"\chi_{A_i}", pos="left", size="footnotesize")
    c.label((10 * S + 0.15, 0.5 * S), r"\textstyle\sum_i \chi_{A_i} = 6", pos="right", size="footnotesize")
    c.text((10 * S + 0.15, 1.5 * S), "6 heads", pos="right", size="footnotesize")
