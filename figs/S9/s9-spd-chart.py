"""S9, Chapter 4, fig:spd-chart. A chart for speeds: metres in each second over kilometres in each hour. 1 m/s is
3.6 km/h, so 5 m/s is 18 km/h, 10 m/s is 36 km/h and 25 m/s is 90 km/h. The helper asserts the ratio 1 : 3.6."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure
from _s9 import double_line

MS = [0, 1, 5, 10, 15, 20, 25]
K = F(36, 10)


@figure("s9-spd-chart", size=(FULL, 1.3), alt="A double number line with 0, 1, 5, 10, 15, 20, 25 metres in each second on top and 0, 3.6, 18, 36, 54, 72, 90 kilometres in each hour below.")
def chart(c):
    kmh = [K * v for v in MS]
    assert kmh[3] == 36 and kmh[-1] == 90
    double_line(c, MS, kmh, length=8.4, names=("m/s", "km/h"), marked=(3,), link_all=True)
