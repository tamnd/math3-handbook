"""S9, Chapter 4, fig:spd-opening. Mai walks 1.2 km to school in 15 minutes and Leo cycles 3 km in 12 minutes. Each
track shows where the friend is every 3 minutes, to one scale of distance. The gaps between the dots are the
distances of 3 minutes: 0.24 km for Mai and 0.75 km for Leo."""

from fractions import Fraction

from mhb.figlib import FULL, figure
from s9kit_spd import track

MAI = (Fraction(12, 10), 15)     # km, minutes
LEO = (Fraction(3), 12)
STEP = 3                          # minutes between dots
SCALE = 1.45                      # canvas cm for 1 km


def positions(km, minutes):
    v = km / minutes                       # km in one minute
    return [v * t for t in range(0, minutes + 1, STEP)]


@figure("s9-spd-opening", size=(FULL, 1.35), alt="Two tracks to one scale. Mai's dots every 3 minutes are 0.24 km apart and end at 1.2 km after 15 minutes. Leo's dots are 0.75 km apart and end at 3 km after 12 minutes.")
def opening(c):
    pm, pl = positions(*MAI), positions(*LEO)
    assert pm[-1] == MAI[0] and pl[-1] == LEO[0]
    assert pm[1] == Fraction(24, 100) and pl[1] == Fraction(3, 4)
    track(c, pm, y=1.2, scale=SCALE, color="ink", label="Mai walks", marks=[f"{t}" for t in range(0, 16, STEP)],
          end=3)
    c.label((float(pm[-1]) * SCALE, 1.2), r"1.2\ \text{km}", pos="above", size="small", gap=4)
    track(c, pl, y=0.0, scale=SCALE, label="Leo cycles", marks=[f"{t}" for t in range(0, 13, STEP)])
    c.label((float(pl[-1]) * SCALE, 0.0), r"3\ \text{km}", pos="above", size="small", gap=4)
    c.text((3 * SCALE + 0.5, 0.6), "minutes under the dots", pos="right", size="footnotesize")
