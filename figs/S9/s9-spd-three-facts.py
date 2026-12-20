"""S9, Chapter 4, fig:spd-three-facts. (a) A trip of 3 hours at 60 km/h as a bar of 3 equal boxes, one box for each
hour, so the distance is 3 groups of 60 km. (b) The three facts in one triangle: cover the quantity that you want,
and the other two show how to find it."""

from mhb.figlib import FULL, figure
from mhb.figlib import school as s

SPEED, HOURS = 60, 3


@figure("s9-spd-three-facts", size=(FULL, 1.75), panels=2, ratios=(1.35, 1), share=False, alt="Left: a bar of three boxes of 60 km, one for each hour, with a brace of 180 km. Right: a triangle with distance at the top and speed times time at the bottom.")
def facts(a, b):
    d = SPEED * HOURS
    assert d == 180
    s.bar(a, [1] * HOURS, labels=[str(SPEED)] * HOURS, unit=1.3, h=0.7, total=rf"{d}\ \text{{km}}")
    for k in range(HOURS):
        a.text((1.3 * k + 0.65, -0.25), f"hour {k + 1}", pos="center", size="footnotesize")
    a.caption = r"3 hours at 60 km/h"
    w, h = 4.2, 2.4
    b.polygon([(0, 0), (w, 0), (w / 2, h)], color="ink", width=0.8)
    b.path([(w * 0.22, h * 0.45), (w * 0.78, h * 0.45)], color="ink", width=0.8)
    b.path([(w / 2, 0), (w / 2, h * 0.45)], color="ink", width=0.8)
    b.text((w / 2, h * 0.66), "distance", pos="center", size="small")
    b.text((w * 0.31, h * 0.2), "speed", pos="center", size="small")
    b.text((w * 0.69, h * 0.2), "time", pos="center", size="small")
    b.label((w / 2, h * 0.2), r"\times", pos="center", color="accent", halo=True)
    b.caption = "a memory aid"
