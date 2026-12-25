"""N5, Chapter 7, fig:argp-open.

The open mapping theorem for f(z) = z^2 + z on the unit disc. Panel (a): the unit disc, the point a = 0.3 + 0.3i
and the small disc D(a, 0.25). Panel (b): the image of the unit circle, the image of the small circle |z - a| =
0.25, and the largest disc about f(a) that stays inside the image of the small circle. Its radius delta is the least
distance from f(a) to f(|z - a| = 0.25), here about 0.36. The image of the small disc contains D(f(a), delta), so
f(a) is an inner point of f(D).

The method: the program samples the two image curves, computes delta as the least distance, and checks that the image
of the small circle winds once about f(a) (f is injective near a since f'(a) != 0).
"""

import cmath
import math

from mhb.figlib import FULL, figure


def f(z):
    return z * z + z


A = 0.3 + 0.3j
RHO = 0.25
N = 1000
BIG = [f(cmath.exp(2j * math.pi * k / N)) for k in range(N + 1)]
SMALL = [f(A + RHO * cmath.exp(2j * math.pi * k / N)) for k in range(N + 1)]
FA = f(A)
DELTA = min(abs(w - FA) for w in SMALL)
TURN = sum(cmath.phase((SMALL[k + 1] - FA) / (SMALL[k] - FA)) for k in range(N)) / (2 * math.pi)
assert abs(TURN - 1) < 1e-9 and 0.35 < DELTA < 0.38
ALT = ("Two panels. On the left, the unit disc with a point a in the first quadrant and a small disc around it. On "
       "the right, a closed curve that crosses itself at minus 1 and has a small inner loop on the left, the image "
       "of the unit circle, and inside it a small closed curve around the point f of a, with a shaded disc about f "
       "of a that fits inside the small curve.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n5-argp-open", size=(FULL, 2.3), panels=2, share=False, ratios=(1, 1.35), alt=ALT)
def open_map(a, b):
    a.view(-1.3, 1.4, -1.25, 1.3)
    halo_axes(a, -1.2, 1.2, -1.15, 1.15, xlabel="x", ylabel="y", xticks=[], yticks=[], over=0.1)
    a.circle((0, 0), 1, color="ink", width=0.8)
    a.region([(A.real + RHO * math.cos(t), A.imag + RHO * math.sin(t))
              for t in [2 * math.pi * k / 100 for k in range(100)]], color="accent", edge="accent")
    a.point((A.real, A.imag), color="ink", r=1.5)
    a.label((A.real, A.imag), "a", pos="above right", size="scriptsize", gap=1.2)
    a.caption = "The disc $D(a, 0.25)$"
    b.view(-1.35, 2.45, -1.9, 1.95)
    halo_axes(b, -1.25, 2.25, -1.8, 1.8, xlabel="u", ylabel="v", xticks=[1], yticks=[-1, 1], over=0.1)
    b.curve([(w.real, w.imag) for w in BIG], color="ink", width=0.8)
    b.curve([(w.real, w.imag) for w in SMALL], color="accent", width=0.9)
    b.region([(FA.real + DELTA * math.cos(t), FA.imag + DELTA * math.sin(t))
              for t in [2 * math.pi * k / 100 for k in range(100)]], color="accent", k=0.6)
    b.point((FA.real, FA.imag), color="ink", r=1.5)
    b.label((FA.real, FA.imag), "f(a)", pos="below", size="scriptsize", gap=1.2, halo=True)
    b.caption = "The disc $D(f(a), \\delta)$ inside $f(D(a, 0.25))$"
