"""S4, Chapter 11, fig:s4-est4-trip. Two steps with one estimate: a class trip costs 1850 for the bus and 28
tickets at 45. Rounded up, the bus is 1900 and the tickets are 30 x 50 = 1500, so the trip costs at most 3400,
and 3500 is enough. The exact cost is 1850 + 1260 = 3110.

Method: stacked bars to scale (one unit as 0.0012 in), the bus part then the ticket part, for the overestimate and
for the exact cost, with a dashed line at 3500; the code checks 28 x 45 = 1260, 1850 + 1260 = 3110 and
1900 + 1500 = 3400 <= 3500.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from s4kit_est4 import FILL, LIGHT, rect  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

assert 28 * 45 == 1260 and 1850 + 1260 == 3110 and 1900 + 30 * 50 == 3400 <= 3500
assert 1850 <= 1900 and 28 <= 30 and 45 <= 50
U = 0.0012
H = 0.34
ROWS = [("rounded up", 1900, 1500, "1900", "30 \\times 50 = 1500"), ("exact", 1850, 1260, "1850", "28 \\times 45 = 1260")]


@figure("s4-est4-trip", size=(FULL * 0.85, 1.5), alt="Two stacked bars and a dashed line at 3500. The upper bar is 1900 for the bus and 1500 for the tickets, and it ends before the line. The lower bar is 1850 and 1260, and it is shorter still.")
def trip(c):
    for k, (name, bus, tickets, bus_label, ticket_label) in enumerate(ROWS):
        y = -k * (H + 0.25)
        rect(c, 0, y, bus * U, y + H, fill=LIGHT if k == 0 else FILL)
        rect(c, bus * U, y, (bus + tickets) * U, y + H, fill="white")
        c.label((bus * U / 2, y + H / 2), bus_label, pos="center", size="small")
        c.label(((bus + tickets / 2) * U, y + H / 2), ticket_label, pos="center", size="small")
        c.label((0, y + H / 2), name, pos="left", size="small", gap=1.5, math=False)
    top, bottom = H + 0.14, -(H + 0.25) - 0.14
    c.segment((3500 * U, bottom), (3500 * U, top), color="accent", width=1.2, dash="dashed")
    c.label((3500 * U, top), "3500", pos="above", size="small", color="accent", gap=1, math=False)
    c.label((1900 * U / 2, top), "bus", pos="above", size="small", gap=1, math=False)
    c.label(((1900 + 750) * U, top), "tickets", pos="above", size="small", gap=1, math=False)
