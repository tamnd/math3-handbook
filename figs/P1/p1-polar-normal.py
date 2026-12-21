"""P1, Chapter 7, fig:jd-polar-normal. Two independent standard normal variables in polar form.

Panel (a): 400 pairs from the method of Box and Muller, R = sqrt(-2 log U1) and Theta = 2 pi U2, with the circles
r = 1 and r = 2 and the polar coordinates (r, theta) of one point. Panel (b): a histogram of the 400 distances with
the bin width 0.25, scaled as a density, and the density r exp(-r^2/2). The program checks the fraction of points
inside each circle against 1 - exp(-r^2/2).
"""

import math
import random

from mhb.figlib import FULL, figure, style, tint

rng = random.Random(1958)
PAIRS = []
for _ in range(400):
    u1, u2 = 1 - rng.random(), rng.random()
    r, t = math.sqrt(-2 * math.log(u1)), 2 * math.pi * u2
    PAIRS.append((r * math.cos(t), r * math.sin(t), r, t))
for rad in (1, 2):
    frac = sum(p[2] <= rad for p in PAIRS) / 400
    assert abs(frac - (1 - math.exp(-rad * rad / 2))) < 0.05, (rad, frac)
W, TOP = 0.25, 4.0
assert max(p[2] for p in PAIRS) < TOP
BINS = [sum(k * W <= p[2] < (k + 1) * W for p in PAIRS) / (400 * W) for k in range(int(TOP / W))]
SHOW = min((p for p in PAIRS if 1.4 < p[2] < 2.3 and 0.4 < p[3] < 1.2), key=lambda p: abs(p[3] - 0.8))

ALT = ("Two panels. (a) A round cloud of 400 dots around the origin with two circles of radius 1 and 2; one dot is "
       "joined to the origin by a segment marked r, with the angle theta marked from the x axis. (b) A histogram that "
       "rises from 0 to a peak near 1 and falls to almost nothing by 3.5, with the smooth curve r times e to the "
       "minus r squared over 2 on top.")


@figure("p1-polar-normal", size=(FULL, 2.4), panels=2, share=False, ratios=(1, 1.25), aspect="auto", alt=ALT)
def polar(a, b):
    a.view(-3.3, 3.3, -3.3, 3.3)
    sx, sy, _, st = SHOW
    r_at = (sx / 2 - 0.32 * math.sin(st), sy / 2 + 0.32 * math.cos(st))
    t_at = (0.85 * math.cos(st / 2), 0.85 * math.sin(st / 2))
    for x, y, _, _ in PAIRS:
        if min(math.dist((x, y), r_at), math.dist((x, y), t_at)) > 0.3:
            a.point((x, y), r=0.6, color="accent")
    for rad in (1, 2):
        a.circle((0, 0), rad, color="ink", width=style.VECTOR)
    a.segment((-3.3, 0), (3.3, 0), color="muted", width=style.AXIS)
    a.segment((0, -3.3), (0, 3.3), color="muted", width=style.AXIS)
    x, y, r, t = SHOW
    a.segment((0, 0), (x, y), color="ink", width=style.VECTOR)
    a.point((x, y), r=1.8, color="ink")
    a.label(r_at, "r", pos="center", size="footnotesize")
    a.arc((0, 0), 0.7, 0, math.degrees(t), color="ink", width=style.GRID)
    a.label(t_at, r"\theta", pos="center", size="footnotesize", halo=True)
    a.label((2, 0), "2", pos="below right", size="footnotesize")
    a.caption = "400 pairs $(X, Y)$"
    for k, h in enumerate(BINS):
        if h > 0:
            b.polygon([(k * W, 0), ((k + 1) * W, 0), ((k + 1) * W, h), (k * W, h)], fill=tint("accent", 0.7),
                      color="ink", width=style.GRID)
    b.function(lambda s: s * math.exp(-s * s / 2), 0, TOP, color="ink", width=style.CURVE)
    b.axes(0, TOP, 0, 0.75, xlabel="r", ylabel="", xticks=[1, 2, 3, 4], yticks=[0.2, 0.4, 0.6], halo=True)
    b.caption = r"the distances $R$"
