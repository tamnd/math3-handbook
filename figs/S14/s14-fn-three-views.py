"""S14, Chapter 1, fig:fn-three-views. One rule in three views: words, a table of values and a graph. The rule is
the cost of the bike rental, 4 for each hour and 6 at the start."""

from mhb.figlib import FULL, figure, tint
from _s14 import dot, plane, table

RULE = (4, 6)


@figure("s14-fn-three-views", size=(FULL, 2.7), alt="Three panels. Left: a box with the words: the cost is 4 for each hour, and 6 more at the start. Middle: a table with the hours 1 to 5 in the top row and the costs 10, 14, 18, 22 and 26 in the bottom row. Right: a graph with the hours across, from 0 to 5, and the cost up, from 0 to 30, with five dots at (1, 10), (2, 14), (3, 18), (4, 22) and (5, 26).")
def three_views(c):
    c.rounded_rect(0, 0.4, 2.6, 2.2, 0.12, color="ink", width=0.6, fill=tint("accent", 0.9))
    for k, words in enumerate(["The cost is 4", "for each hour,", "and 6 more", "at the start."]):
        c.text((1.3, 1.95 - 0.38 * k), words, pos="center", size="footnotesize")
    hours = [1, 2, 3, 4, 5]
    table(c, [["h"] + [str(h) for h in hours], ["c"] + [str(RULE[0] * h + RULE[1]) for h in hours]],
          at=(3.0, 1.85), cw=0.42, rh=0.5, first=0.42, size="footnotesize")
    P = plane(c, 0, 5, 0, 30, ux=0.36, uy=0.07, xstep=1, ystep=5, xevery=1, yevery=2, names=("h", "c"),
              at=(6.4, 0.1))
    for h in hours:
        dot(c, P, (h, RULE[0] * h + RULE[1]), check=RULE, r=2.0)
