"""T8, Chapter 10, fig:dsun-abc. The equations a + b = c of coprime positive integers with c < 1000, and their radicals.

The program lists all 151896 equations and finds the 31 with rad(abc) < c. It draws all these, and one other point per small cell.
"""

from math import gcd, log

from mhb.figlib import figure

TOP = 1000
RAD = [1] * TOP
for p in range(2, TOP):
    if RAD[p] == 1:
        for k in range(p, TOP, p):
            RAD[k] *= p
TOTAL, HITS, CELLS = 0, [], {}
for c0 in range(2, TOP):
    for a in range(1, c0 // 2 + 1):
        if gcd(a, c0) == 1:
            TOTAL += 1
            r = RAD[a] * RAD[c0 - a] * RAD[c0]
            q = (log(r), log(c0))
            if r < c0:
                HITS.append((q[1] / q[0], a, c0 - a, c0, q))
            else:
                CELLS.setdefault((int(q[0] / 0.24), int(q[1] / 0.12)), q)
HITS.sort(reverse=True)
assert TOTAL == 151896 and len(HITS) == 31 and HITS[0][1:4] == (3, 125, 128) and f"{HITS[0][0]:.4f}" == "1.4266"

ALT = ("A cloud of small points in a plane, with log rad(abc) from 0 to 20 on the horizontal axis and log c from 0 to 7 on the "
       "vertical axis. Almost all points are to the right of the line where both are equal. 31 larger points are above the line. "
       "The point of 3 + 125 = 128 is the farthest from it in proportion.")


@figure("t8-dsun-abc", size=(5.0, 2.9), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.8, 20.9, -0.9, 8.4)
    c.axes(0, 19.8, 0, 7.6, xlabel=r"\log\mathrm{rad}(abc)", ylabel=r"\log c", xticks=[5, 10, 15], yticks=[2, 4, 6], zero="0", over=0)
    c.scatter([(round(x, 3), round(y, 3)) for x, y in CELLS.values()], color="muted", r=0.45)
    c.path([(0, 0), (7.5, 7.5)], color="ink", width=0.8)
    for _, _, _, _, q in HITS:
        c.point(q, color="series2", r=1.5)
    c.label(HITS[0][4], "3 + 125 = 128", pos="left", size="footnotesize", gap=1.2)
