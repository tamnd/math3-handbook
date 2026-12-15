"""S9, Chapter 4, fig:spd-there-back. Two trips with the speeds 60 km/h and 40 km/h, as bars of hours: each box is
one hour, with the kilometres of that hour in it. (a) Equal distances: 120 km out takes 2 hours and 120 km back
takes 3 hours, so 240 km in 5 hours, an average of 48 km/h. (b) Equal times: 1 hour at each speed, so 100 km in 2
hours, an average of 50 km/h."""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint
from mhb.figlib import school as s

FAST, SLOW, WAY = 60, 40, 120
U = 0.9


@figure("s9-spd-there-back", size=(FULL, 1.35), panels=2, ratios=(5, 2.6), share=True, alt="Left: a bar of 5 hour boxes, two of 60 km and three of 40 km, 240 km in 5 hours. Right: a bar of 2 hour boxes, 60 km and 40 km, 100 km in 2 hours.")
def there_back(a, b):
    t1, t2 = F(WAY, FAST), F(WAY, SLOW)
    assert (t1, t2) == (2, 3)
    avg = F(2 * WAY) / (t1 + t2)
    assert avg == 48
    parts = [1] * int(t1 + t2)
    labs = [str(FAST)] * int(t1) + [str(SLOW)] * int(t2)
    fills = [tint("accent", 0.78)] * int(t1) + ["white"] * int(t2)
    s.bar(a, parts, labels=labs, unit=U, h=0.6, fills=fills, total=r"5\ \text{h}")
    a.caption = r"same distance: $240 \div 5 = 48$ km/h"
    assert F(FAST + SLOW, 2) == 50
    s.bar(b, [1, 1], labels=[str(FAST), str(SLOW)], unit=U, h=0.6, fills=[tint("accent", 0.78), "white"],
          total=r"2\ \text{h}")
    b.caption = r"same time: $100 \div 2 = 50$ km/h"
