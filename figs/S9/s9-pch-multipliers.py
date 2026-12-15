"""S9, Chapter 7, fig:pch-multipliers. The multiplier of a change on one line of percents: a decrease of 20 % takes
100 % to 80 %, a multiplier of 0.8; an increase of 35 % takes 100 % to 135 %, a multiplier of 1.35."""

from mhb.figlib import FULL, figure
from _s9 import hop


@figure("s9-pch-multipliers", size=(FULL, 1.4), alt="A number line of percents from 0 to 150 with a mark at 100. An arrow goes back from 100 to 80, labelled times 0.8, and an arrow goes on from 100 to 135, labelled times 1.35.")
def multipliers(c):
    u = 0.07
    c.path([(0, 0), (150 * u + 0.3, 0)], color="ink", width=0.6, arrow="->")
    for p in range(0, 151, 10):
        c.path([(p * u, -0.08), (p * u, 0.08)], color="ink", width=0.5)
    for p in (0, 50, 80, 100, 135, 150):
        c.label((p * u, 0), f"{p}\\,\\%", pos="below", gap=4.0, size="small")
    c.path([(135 * u, -0.12), (135 * u, 0.12)], color="ink", width=0.8)
    c.point((100 * u, 0), color="accent", r=2.4)
    for q, t in ((80, r"\times 0.8"), (135, r"\times 1.35")):
        hop(c, 100 * u, q * u, 0.2, t, up=True, rise=0.6)