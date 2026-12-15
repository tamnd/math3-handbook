"""S18, Chapter 5, fig:cmpd-deposits (04-cmpd-saving.md).

Deposits of 1000 at the ends of years 1..4 at 5 %, each carried to the end of year 4: 1000 * 1.05^(4-k).
"""
from mhb.figlib import FULL, figure

vals = {k: 1000 * 1.05 ** (4 - k) for k in range(1, 5)}
assert abs(sum(vals.values()) - 4310.125) < 1e-9
assert all(abs(vals[k] - v) < 1e-9 for k, v in zip(range(1, 5), [1157.625, 1102.5, 1050, 1000]))
SHOW = {1: "1157.63", 2: "1102.50", 3: "1050", 4: "1000"}


@figure("s18-cmpd-deposits", size=(FULL * 0.95, 2.4), alt="A time line for the years 0 to 4. Deposits of 1000 at the ends of years 1, 2, 3 and 4 are carried by arrows to the end of year 4, where they are worth 1157.63, 1102.50, 1050 and 1000. Their sum is 4310.13.")
def deposits(c):
    c.number_line(0, 4, step=1, y=0, arrows="->")
    c.text((2, -0.75), "end of year", size="footnotesize")
    for k in range(1, 5):
        y = 5 - k
        c.point((k, y), color="series2")
        c.label((k, y), "1000", pos="left", size="footnotesize", color="series2")
        c.segment((k, 0), (k, y), color="light", dash="dotted")
        if k < 4:
            c.arrow((k + 0.08, y), (3.92, y), color="series1", label=r"\times 1.05" if k == 3 else rf"\times 1.05^{{{4 - k}}}", at=0.5, pos="above")
        c.label((4, y), SHOW[k], pos="right", size="footnotesize")
    c.segment((4.2, 0.55), (4.95, 0.55), color="ink")
    c.label((4, 0.3), "4310.13", pos="right", size="footnotesize")
