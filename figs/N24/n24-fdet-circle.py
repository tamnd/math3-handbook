"""N24, Chapter 2, fig:fdet-circle. The number f(z) = |(1 - z) e^z| e^(-|z|^2/2) and the place where it is 1.

Left: f on the circles |z| = 1/2, 1 and 2 as a function of the angle t of z. Right: the circle |z - 1| = 1, where
|z|^2 = 2 Re z and f = 1, with the points where it meets the three circles. The program checks f <= 1 on a grid,
f = 1 on the circle |z - 1| = 1, f(1) = 0, and the angles with cos t = r/2.
"""

import cmath
import math

from mhb.figlib import FULL, figure


def f(z):
    return abs((1 - z) * cmath.exp(z)) * math.exp(-abs(z) ** 2 / 2)


RADII = (0.5, 1.0, 2.0)
ANGLE = [math.acos(r / 2) for r in RADII]
for _i in range(-60, 61):
    for _j in range(-60, 61):
        _z = complex(_i, _j) / 15
        assert f(_z) <= 1 + 1e-12
        if abs(abs(_z - 1) - 1) > 0.02:
            assert f(_z) < 1 - 1e-7 or abs(_z) < 0.2
for _k in range(48):
    assert abs(f(1 + cmath.exp(2j * math.pi * _k / 48)) - 1) < 1e-12
for _r, _t in zip(RADII, ANGLE):
    assert abs(f(cmath.rect(_r, _t)) - 1) < 1e-12 and abs(abs(cmath.rect(_r, _t) - 1) - 1) < 1e-7
assert f(1) == 0
STYLE = (("series1", "solid"), ("series2", "dashed"), ("series3", "dotted"))

ALT = ("Left: three curves over the angle from -pi to pi, all at most 1. The solid one, for r = 0.5, has a small dip "
       "at 0 and touches 1 on both sides. The dashed one, for r = 1, touches 1 at -pi/3 and pi/3 and falls to 0 at "
       "the angle 0. The dotted one, for r = 2, is near 0 for large angles and touches 1 at the angle 0. Right: "
       "three circles around 0 with the radii 0.5, 1 and 2, and a thick circle with center 1 and radius 1. Dots mark "
       "the points where the thick circle meets the others.")


@figure("n24-fdet-circle", size=(FULL * 0.86, 2.5), panels=2, share=False, ratios=(1.25, 1), aspect="auto", alt=ALT)
def circle(a, b):
    p = math.pi
    a.axes(-p, p, 0, 1, xlabel=r"\theta", ylabel="", xticks=[-p, -p / 3, 0, p / 3, p], yticks=[0.5, 1],
           xticklabels=[r"-\pi", r"-\frac{\pi}{3}", "0", r"\frac{\pi}{3}", r"\pi"], over=0.12, zero="", origin=(-p, 0))
    a.segment((-p, 1), (p, 1), color="muted", width=0.5)
    for r, t, (col, dash) in zip(RADII, ANGLE, STYLE):
        a.function(lambda s, r=r: f(cmath.rect(r, s)), -p, 0, n=160, color=col, width=1.2, dash=dash)
        a.function(lambda s, r=r: f(cmath.rect(r, s)), 0, p, n=160, color=col, width=1.2, dash=dash)
        a.points([(s, 1) for s in ({0.0} if t < 1e-6 else {t, -t})], color=col, r=1.7)
    a.label((-2.6, 0.73), "r = 0.5", pos="center", size="scriptsize", color="series1")
    a.label((-1.93, 0.48), "r = 1", pos="center", size="scriptsize", color="series2")
    a.label((1.0, f(cmath.rect(2, 1.0))), "r = 2", pos="above right", size="scriptsize", color="series3", gap=2)
    b.aspect = "equal"
    b.axes(-2, 2.2, -2, 2, xlabel="", ylabel=r"\operatorname{Im} z", xticks=[], yticks=[],
           over=0.35, zero="")
    b.label((2.55, 0), r"\operatorname{Re} z", pos="below", gap=3)
    for r, t, (col, dash) in zip(RADII, ANGLE, STYLE):
        b.circle((0, 0), r, color=col, width=0.8, dash=dash)
    b.circle((1, 0), 1.0, color="ink", width=1.5)
    for r, t, (col, dash) in zip(RADII, ANGLE, STYLE):
        b.points([(r * math.cos(s), r * math.sin(s)) for s in ({0.0} if t < 1e-6 else {t, -t})], color=col, r=1.9)
    b.point((1, 0), color="ink", hollow=True, r=1.9)
    b.label((1, 0), "1", pos="below right", size="scriptsize", gap=2.5)
