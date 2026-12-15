"""S20, Chapter 2, fig:ari-calendar (05-ari-uses.md).

A month of 31 days that starts on a Tuesday, as a grid with one column for each day of the week. The Fridays 4,
11, 18, 25 form an arithmetic sequence with d = 7 and are tinted. Day 30 is 26 days after day 4, and 26 = 3 * 7 + 5,
so it is 5 days of the week after Friday: a Wednesday. It is circled.
"""
from mhb.figlib import FULL, figure

DAYS = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
START = 1          # day 1 is in column 1, a Tuesday


def cell(d):
    i = START + d - 1
    return i % 7, i // 7


assert DAYS[cell(4)[0]] == "Fr" and [d for d in range(1, 32) if cell(d)[0] == 4] == [4, 11, 18, 25]
assert DAYS[cell(30)[0]] == "We" and (30 - 4) % 7 == 5


@figure("s20-ari-calendar", size=(FULL * 0.55, 1.95), alt="A calendar grid of a month of 31 days with columns Monday to Sunday. Day 1 is a Tuesday. The Friday column holds 4, 11, 18 and 25 and is tinted. Day 30, a Wednesday, is circled.")
def calendar(c):
    c.region([(4, 0.5), (5, 0.5), (5, -4.5), (4, -4.5)], color="accent", k=0.8)
    for i, name in enumerate(DAYS):
        c.text((i + 0.5, 0.9), name, size="scriptsize")
    for d in range(1, 32):
        col, row = cell(d)
        c.text((col + 0.5, -row), str(d), size="footnotesize")
    c.circle((cell(30)[0] + 0.5, -cell(30)[1]), 0.42, color="ink")
    c.segment((0, 0.5), (7, 0.5), color="muted")
