"""S10, Chapter 1, fig:bz-week. The temperature at 7 in the morning on each day of one week, as bars that go up
from 0 for a temperature above zero and down for one below zero."""

from mhb.figlib import FULL, figure, tint
from _s10 import nf

DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
TEMP = [-3, -7, 2, 0, -1, 4, -5]
U = 0.17          # one degree on the canvas
W, GAP = 0.45, 0.3


@figure("s10-bz-week", size=(FULL, 2.2), alt="A bar chart of the temperatures at 7 in the morning: -3, -7, 2, 0, -1, 4 and -5 degrees from Monday to Sunday. Bars below zero go down from the zero line.")
def week(c):
    x0 = 0.6
    for t in range(-8, 6, 2):
        c.path([(x0 - 0.1, t * U), (x0 + len(DAYS) * (W + GAP), t * U)], color="light", width=0.4)
        c.label((x0 - 0.12, t * U), nf(t), pos="left", size="footnotesize", gap=1.5)
    c.path([(x0, -8.5 * U), (x0, 5.5 * U)], color="ink", width=0.6)
    c.path([(x0 - 0.1, 0), (x0 + len(DAYS) * (W + GAP), 0)], color="ink", width=0.9)
    c.text((x0 - 0.5, 5.9 * U), "°C", pos="above", size="footnotesize")
    for i, (d, t) in enumerate(zip(DAYS, TEMP)):
        xa = x0 + GAP / 2 + i * (W + GAP)
        if t != 0:
            fill = tint("accent", 0.55) if t < 0 else "white"
            c.polygon([(xa, 0), (xa + W, 0), (xa + W, t * U), (xa, t * U)], fill=fill, color="ink", width=0.6)
        c.label((xa + W / 2, t * U), nf(t), pos="below" if t < 0 else "above", size="footnotesize", gap=1.5)
        c.text((xa + W / 2, 6.2 * U), d, pos="above", size="footnotesize")
