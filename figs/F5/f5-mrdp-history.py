"""F5, Chapter 13, fig:mrdp-history. A time line of Hilbert's tenth problem from 1900 to 1984.

The events and their years are EVENTS of f5mrdp, which checks each year against the key of its paper in refs. Each
event has a leader line from the axis to its words, above or below, at the level given in LEVEL.
"""
from f5mrdp import EVENTS

from mhb.figlib import FULL, figure, tint

Y0, Y1 = 1900, 1990
SX = 0.11
# level of the words of each event (above the axis when positive), and the side of the leader they go to
LEVEL = {1900: (0.55, "right"), 1952: (1.35, "left"), 1953: (-0.55, "left"), 1961: (0.55, "right"),
         1970: (-0.55, "right"), 1976: (1.35, "right"), 1984: (-1.35, "right")}
assert sorted(LEVEL) == [y for y, _, _ in EVENTS]

ALT = ("A horizontal time line from 1900 to 1990 with seven marks: 1900 Hilbert's tenth problem, 1952 Robinson's "
       "hypothesis, 1953 Davis: normal form, 1961 Davis, Putnam, Robinson, 1970 Matiyasevich: m = n to the k, 1976 "
       "the prime polynomial, 1984 the register proof.")


def X(year):
    return SX * (year - Y0)


@figure("f5-mrdp-history", size=(FULL, 1.5), alt=ALT)
def history(c):
    c.path([(X(Y0) - 0.2, 0), (X(Y1), 0)], color="ink", width=0.5, arrow="->")
    for yr in range(Y0, Y1, 10):
        c.tick((X(yr), 0), (0, 1), length=2.0)
    for yr in (1900, 1950):
        c.label((X(yr), 0), str(yr), pos="below", size="scriptsize", color="muted")
    for yr, _, words in EVENTS:
        lev, side = LEVEL[yr]
        c.helper((X(yr), 0), (X(yr), lev))
        c.point((X(yr), 0), r=1.6, color="accent")
        c.label((X(yr), lev), rf"{yr} \ {words}", pos=side, size="scriptsize")
