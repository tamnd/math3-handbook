"""S9, Chapter 8, fig:sint-find-time. Finding the time: 800 at 5 % earns 40 a year. To grow to 1000 it needs 200 of
interest, which is 5 years of 40."""

from mhb.figlib import FULL, figure
from _s9 import hop


@figure("s9-sint-find-time", size=(FULL, 1.3), alt="A number line from 800 to 1000 with five equal hops, each labelled plus 40.")
def find_time(c):
    u = 0.045
    assert 800 * 5 // 100 == 40 and (1000 - 800) // 40 == 5
    c.path([(-0.2, 0), (200 * u + 0.5, 0)], color="ink", width=0.6, arrow="->")
    for k in range(6):
        x = 40 * k * u
        c.path([(x, -0.1), (x, 0.1)], color="ink", width=0.6)
        c.label((x, 0), str(800 + 40 * k), pos="below", gap=3.5, size="small")
        if k < 5:
            hop(c, x, x + 40 * u, 0.15, "+40", rise=0.45)
    c.point((0, 0), color="accent", r=2.4)
    c.point((200 * u, 0), color="accent", r=2.4)
