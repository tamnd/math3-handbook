"""N5, Chapter 7, fig:argp-count.

The function f(z) = (z - 1/2)(z + 2i/5)(z - 9/5) has the zeros 1/2 and -2i/5 inside the unit circle and the zero 9/5
outside it. Panel (a): the circle and the three zeros. Panel (b): the image f(gamma) of the circle, run
counterclockwise, and the positive real ray from 0. The image crosses the ray twice, each time from below to above,
that is counterclockwise: 2 is the number of zeros inside. One crossing belongs to the small inner loop and one to
the large outer loop.

The method: the program samples the image, finds the sign changes of Im f where Re f > 0, and checks that the signed
count and the total change of the argument both give 2.
"""

import cmath
import math

from mhb.figlib import FULL, figure

ZEROS = (0.5, -0.4j, 1.8)


def f(z):
    return (z - ZEROS[0]) * (z - ZEROS[1]) * (z - ZEROS[2])


N = 4000
T = [2 * math.pi * k / N for k in range(N + 1)]
IMG = [f(cmath.exp(1j * t)) for t in T]
TURN = sum(cmath.phase(IMG[k + 1] / IMG[k]) for k in range(N))
assert abs(TURN - 4 * math.pi) < 1e-9
UP, DOWN = [], []
for k in range(N):
    p, q = IMG[k], IMG[k + 1]
    if p.imag < 0 <= q.imag and p.real > 0:
        UP.append(p.real - p.imag * (q.real - p.real) / (q.imag - p.imag))
    if p.imag >= 0 > q.imag and p.real > 0:
        DOWN.append(p.real - p.imag * (q.real - p.real) / (q.imag - p.imag))
assert len(UP) == 2 and not DOWN
ALT = ("Two panels. On the left, the unit circle with two dots inside it and one dot outside on the positive real "
       "axis. On the right, a closed curve that winds twice around the origin, a small loop and a large one, and a ray "
       "along the positive real axis. Dots mark the two points where the curve crosses the ray, both upward.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-argp-count", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def count(a, b):
    a.view(-1.35, 2.15, -1.3, 1.35)
    halo_axes(a, -1.25, 2.0, -1.2, 1.2, xlabel="x", ylabel="y", xticks=[], yticks=[], over=0.1)
    a.circle((0, 0), 1, color="accent", width=1.0)
    for z in ZEROS:
        a.point((z.real, z.imag), color="ink", r=1.8)
    a.label((0.5, 0), "1/2", pos="above", size="scriptsize")
    a.label((0, -0.4), "-2i/5", pos="left", size="scriptsize")
    a.label((1.8, 0), "9/5", pos="above", size="scriptsize")
    a.caption = "Two zeros inside $|z| = 1$"
    xs = [w.real for w in IMG]
    ys = [w.imag for w in IMG]
    b.view(min(xs) - 0.3, max(xs) + 0.5, min(ys) - 0.3, max(ys) + 0.3)
    b.curve(list(zip(xs, ys)), color="accent", width=0.9)
    b.arrow((0, 0), (max(xs) + 0.4, 0), color="ink", width=0.6)
    b.point((0, 0), color="ink", r=1.5)
    b.label((0, 0), "0", pos="above", size="scriptsize")
    for x in UP:
        b.point((x, 0), color="ink", r=1.6)
        b.label((x, 0), "+", pos="above right", size="scriptsize", gap=1.4)
    b.caption = "Two crossings of the ray from $0$"
