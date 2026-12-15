"""S9, Chapter 4, fig:spd-not-steady. Where a car and a bus are after each minute, to one scale of distance. The car
goes 1 km in each minute: equal gaps, a steady speed. The bus goes 0.5 km, stops for a minute, then goes 0.8, 0.3
and 0.8 km: unequal gaps, no steady speed. Both end at their own distance after 5 minutes."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure
from s9kit_spd import track

CAR = [F(k) for k in range(6)]
BUS_STEPS = [F(5, 10), F(0), F(8, 10), F(3, 10), F(8, 10)]
SCALE = 1.5


@figure("s9-spd-not-steady", size=(FULL, 1.35), alt="Two tracks with a dot each minute. The car's dots are 1 km apart. The bus's dots have unequal gaps, and two dots sit at one place where the bus stops.")
def not_steady(c):
    bus = [F(0)]
    for s in BUS_STEPS:
        bus.append(bus[-1] + s)
    gaps = {CAR[k + 1] - CAR[k] for k in range(5)}
    assert gaps == {1}
    assert len(set(BUS_STEPS)) > 1 and bus[-1] == F(24, 10)
    track(c, CAR, y=1.2, scale=SCALE, label="car", end=5)
    track(c, bus, y=0.0, scale=SCALE, color="ink", label="bus", end=5,
          marks=["0", "1", "", "3", "4", "5"])
    c.label((float(bus[2]) * SCALE, 0.0), "2", pos="above", size="footnotesize", gap=3)
    c.text((5 * SCALE + 0.5, 0.6), "minutes at the dots", pos="right", size="footnotesize")
