"""S9, Chapter 11, fig:ivp-trip. Speeds and times for a trip of 120 km, as a table: when the speed is multiplied by 2
the time is divided by 2, and so on. The product of each column is 120. The table is not a ratio table, so the
check of _s9 is off and this program checks the products."""

from mhb.figlib import FULL, figure
from _s9 import ratio_table

DIST = 120
SPEEDS = [20, 40, 60, 120]


@figure("s9-ivp-trip", size=(FULL, 2.0), alt="A table with speeds 20, 40, 60 and 120 km/h and times 6, 3, 2 and 1 h. Arrows over the speeds say times 2, times 1.5, times 2; arrows under the times say divided by 2, by 1.5, by 2.")
def trip(c):
    times = [DIST // v for v in SPEEDS]
    assert all(v * t == DIST for v, t in zip(SPEEDS, times))
    ratio_table(c, ["speed (km/h)", "time (h)"], list(zip(SPEEDS, times)), cell=(1.3, 0.7), name_w=2.9,
                check=False, ops_top=[(0, 1, r"\times 2"), (1, 2, r"\times 1.5"), (2, 3, r"\times 2")],
                ops_bottom=[(0, 1, r"\div 2"), (1, 2, r"\div 1.5"), (2, 3, r"\div 2")])
