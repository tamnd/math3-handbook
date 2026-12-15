"""T1, Chapter 7, fig:cfr-opening. A rectangle of 67 by 29 cut into squares, the greedy way.

Euclid's algorithm on 67 and 29 cuts off 2 squares of side 29, then 3 of side 9, then 4 of side 2, then 2 of side 1.
The counts 2, 3, 4, 2 are the partial quotients of 67/29 = [2; 3, 4, 2], which the program checks.
"""

from mhb.figlib import FULL, figure


def squares(w, h):
    """The squares of the greedy cut of a w by h rectangle at the origin, as (x, y, side, step)."""
    out, x, y, step = [], 0, 0, 0
    while w and h:
        if w >= h:
            k = w // h
            out += [(x + i * h, y, h, step) for i in range(k)]
            x, w = x + k * h, w - k * h
        else:
            k = h // w
            out += [(x, y + i * w, w, step) for i in range(k)]
            y, h = y + k * w, h - k * w
        step += 1
    return out


SQ = squares(67, 29)
COUNTS = [sum(1 for s in SQ if s[3] == k) for k in range(4)]
assert COUNTS == [2, 3, 4, 2] and [s[2] for s in SQ if s[3] < 4] == [29] * 2 + [9] * 3 + [2] * 4 + [1] * 2
assert sum(s[2] ** 2 for s in SQ) == 67 * 29

ALT = ("A rectangle 67 units wide and 29 high cut into squares: two blue squares of side 29 on the left, three "
       "teal squares of side 9 stacked in the strip on the right, four orange squares of side 2 in a row along the "
       "top of that strip, and two grey squares of side 1 at the top right corner.")

COLORS = ["series1", "series3", "series2", "muted"]


@figure("t1-cfr-opening", size=(FULL, 2.4), alt=ALT)
def rectangle(c):
    for x, y, s, k in SQ:
        c.region([(x, y), (x + s, y), (x + s, y + s), (x, y + s)], color=COLORS[k], k=0.72, edge="ink")
    for x, y, s, k in SQ:
        if s >= 9:
            c.label((x + s / 2, y + s / 2), str(s), pos="center", size="footnotesize" if s == 9 else "")
    c.label((67 / 2, 0), "67", pos="below", size="footnotesize")
    c.label((0, 29 / 2), "29", pos="left", size="footnotesize")
    c.arrow((56.5, 32.5), (60.5, 29.4), color="muted", width=0.5)
    c.text((56, 32.5), "4 squares of side 2, then 2 of side 1", pos="left", size="scriptsize", color="muted")
