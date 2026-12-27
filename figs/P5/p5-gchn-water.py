"""P5, Chapter 10, fig:gchn-water. Water-filling for the noise powers 1, 2, 5 and the budget 4.

The level 3.5 gives the shares 2.5, 1.5 and 0. The program checks that they have the sum 4.
"""

from mhb.figlib import WIDE, figure, tint

NOISE, LEVEL, BUDGET = (1, 2, 5), 3.5, 4
SHARE = [max(LEVEL - n, 0) for n in NOISE]
assert SHARE == [2.5, 1.5, 0] and sum(SHARE) == BUDGET

ALT = ("Three columns of the same width side by side, with the heights 1, 2 and 5 in grey. Above the first two columns "
       "there is water in the accent colour up to the height 3.5, with the amounts 2.5 and 1.5 written in it. A dashed "
       "line at the height 3.5 shows the water level. The third column is higher than the level and has no water.")


@figure("p5-gchn-water", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def water(c):
    for j, (n, s) in enumerate(zip(NOISE, SHARE)):
        if s:
            c.polygon([(j, n), (j + 1, n), (j + 1, n + s), (j, n + s)], fill=tint("accent", 0.6), color="accent", width=0.8)
            c.label((j + 0.5, n + s / 2), f"P_{j + 1} = {s:g}", pos="center", size="footnotesize")
        c.polygon([(j, 0), (j + 1, 0), (j + 1, n), (j, n)], fill=tint("muted", 0.55), color="ink", width=0.8)
        c.label((j + 0.5, n / 2), f"N_{j + 1} = {n}", pos="center", size="footnotesize")
    c.segment((0, LEVEL), (3.2, LEVEL), color="ink", width=0.9, dash="dashed")
    c.label((3.2, LEVEL), r"\nu = 3.5", pos="right", size="footnotesize")
    c.axes(0, 3, 0, 5.2, xlabel="", ylabel="", xticks=(), yticks=[1, 2, 3, 4, 5], over=0.25, zero="")
