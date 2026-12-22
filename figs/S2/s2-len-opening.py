"""S2, Chapter 9, fig:len-opening. Lan and her dad measure the same table with their hand spans: above the table top, Lan's 6 small hops; below it, Dad's 4 big hops. The table is the same, but the numbers differ.

Method: the table top is a long bar; hop() of the kit for each span, in proportion (Lan's span is 20 parts of the table of 120, Dad's span 30). The code checks that 6 spans of 20 and 4 spans of 30 both make 120.
"""
from mhb.figlib import FULL, figure
from mhb.figlib.school import kid

from s2kit import FILL, LINE, check, hop

TABLE = 120
LAN, DAD = 20, 30
U = 0.07


ALT = ("A long bar for the table top. Above it, Lan: 6 spans, 6 small equal hops from end to end; below it, Dad: 4 "
       "spans, 4 bigger equal hops from end to end.")


@figure("s2-len-opening", size=(FULL, 1.7), alt=ALT)
def opening(c):
    kid(c)
    check("Lan", 6 * LAN, TABLE)
    check("Dad", 4 * DAD, TABLE)
    L = TABLE * U
    c.polygon([(0, 0), (L, 0), (L, 0.3), (0, 0.3)], color="ink", width=LINE, fill=FILL)
    for k in range(6):
        hop(c, k * LAN * U, (k + 1) * LAN * U, y=0.3, height=0.45)
    for k in range(4):
        hop(c, k * DAD * U, (k + 1) * DAD * U, y=-0.05, height=0.6, below=True, color="ink")
    c.text((-0.2, 0.55), "Lan: 6 spans", pos="left", size="large")
    c.text((-0.2, -0.45), "Dad: 4 spans", pos="left", size="large")
