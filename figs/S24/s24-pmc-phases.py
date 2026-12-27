"""S24, Chapter 6, fig:pmc-phases (04-pmc-lissajous.md).

The ratio 1 : 2 with three phases: x = cos t, y = cos(2t + phi). (a) phi = 0: y = 2x^2 - 1, an arc of a parabola
traced back and forth. (b) phi = pi/4. (c) phi = pi/2: y = -sin 2t, a figure eight.
"""
import math

from mhb.figlib import WIDE, figure

for t in (0.2, 1.1, 2.9):
    x = math.cos(t)
    assert abs(math.cos(2 * t) - (2 * x * x - 1)) < 1e-12

ALT = ("Three panels in dashed squares. Panel a: an arc of an upward parabola from (-1, 1) down to (0, -1) and up to "
       "(1, 1). Panel b: a closed curve like a bent figure eight, which crosses itself once below the middle of the "
       "square. Panel c: a figure eight lying on its side.")


@figure("s24-pmc-phases", size=(WIDE, 1.75), panels=3, aspect="equal", alt=ALT)
def phases(*cs):
    n = 400
    for cv, phi, cap in zip(cs, (0, math.pi / 4, math.pi / 2), ("0", r"\tfrac{\pi}{4}", r"\tfrac{\pi}{2}")):
        cv.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="muted", dash="dashed")
        cv.curve([(math.cos(2 * math.pi * i / n), math.cos(4 * math.pi * i / n + phi)) for i in range(n + 1)],
                 width=1.4)
        cv.caption = rf"$\varphi = {cap}$"
