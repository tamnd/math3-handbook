"""S8, Chapter 1, fig:nxt-week, fig:nxt-hops and fig:nxt-gaps: lists of numbers.

fig:nxt-week: a strip of the 15 days from a Monday, numbered 0 (today) to 14; the days 7 and 14 are Mondays again.
fig:nxt-hops: Lan's coins on a number line from 0 to 20: start at 5 and hop 3, to 8, 11, 14 and 17.
fig:nxt-gaps: (a) 12, 19, 26, 33 with the gaps 7, 7, 7; (b) 1, 3, 6, 10, 15 with the gaps 2, 3, 4, 5.

Method: the lists and gaps are computed from their rules, and the code checks the gaps against the text.
"""
from mhb.figlib import FULL, figure, tint
from mhb.figlib.school import jumps, kid

from s8kit_nxt import DAYS, arc_label, check


ALT_NXT_WEEK = ("A strip of 15 days, Mon, Tue, Wed and so on, with numbers under them: today, then 1 to 14. The "
                "three Mondays, at today, 7 and 14, are tinted.")


@figure("s8-nxt-week", size=(FULL, 1.0), alt=ALT_NXT_WEEK)
def week(c):
    kid(c)
    w, h = 0.66, 0.62
    for d in range(15):
        x = d * w
        mon = d % 7 == 0
        c.polygon([(x, 0), (x + w, 0), (x + w, h), (x, h)], color="ink", width=0.5,
                  fill=tint("accent", 0.7) if mon else "white")
        c.label((x + w / 2, h / 2), DAYS[d % 7], pos="center", size="footnotesize", math=False)
        c.label((x + w / 2, 0), "today" if d == 0 else str(d), pos="below", size="normalsize", math=False, gap=3)
    check("day 30 is Wednesday", DAYS[30 % 7], "Wed")


LAN = [5 + 3 * k for k in range(5)]


ALT_NXT_HOPS = ("A number line from 0 to 20. Four hops, each labelled +3, go from 5 to 8, 8 to 11, 11 to 14 and 14 "
                "to 17, with dots at 5, 8, 11, 14 and 17.")


@figure("s8-nxt-hops", size=(FULL, 1.2), alt=ALT_NXT_HOPS)
def hops(c):
    kid(c)
    u = 0.5
    c.number_line(0, 20 * u, step=u, labels=False, size="normalsize")
    for k in range(21):
        c.label((k * u, 0), str(k), pos="below", size="footnotesize" if k not in LAN else "normalsize", gap=3,
                color="accent" if k in LAN else "ink")
    for v in LAN:
        c.point((v * u, 0), color="accent", r=2.6)
    jumps(c, [v * u for v in LAN], labels=["+3"] * 4, height=0.7)
    check("Lan's list", LAN, [5, 8, 11, 14, 17])


def gap_row(c, nums, y, u=1.15):
    xs = [i * u for i in range(len(nums))]
    for x, n in zip(xs, nums):
        c.rounded_rect(x - 0.4, y - 0.3, x + 0.4, y + 0.3, 0.08, color="ink", width=0.6, fill=tint("accent", 0.85))
        c.label((x, y), str(n), pos="center", size="large")
    for a, b, x0, x1 in zip(nums, nums[1:], xs, xs[1:]):
        arc_label(c, x0 + 0.1, x1 - 0.1, y - 0.32, f"+{b - a}", h=0.3)
    return [b - a for a, b in zip(nums, nums[1:])]


ALT_NXT_GAPS = ("Numbers on cards in two rows, with curved links under each pair of neighbours. (a) Equal gaps: 12, "
                "19, 26, 33, with +7, +7, +7 under the links. (b) Gaps that grow: 1, 3, 6, 10, 15, with +2, +3, +4, "
                "+5 under the links.")


@figure("s8-nxt-gaps", size=(FULL, 1.3), panels=2, ratios=(1, 1.2), alt=ALT_NXT_GAPS)
def gaps(a, b):
    kid(a)
    check("equal gaps", gap_row(a, [12, 19, 26, 33], 0), [7, 7, 7])
    a.caption = "equal gaps"
    kid(b)
    check("growing gaps", gap_row(b, [1, 3, 6, 10, 15], 0), [2, 3, 4, 5])
    b.caption = "gaps that grow"
