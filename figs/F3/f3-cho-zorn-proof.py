"""F3, Chapter 7, fig:cho-zorn-proof. The recursion that climbs a chain in the proof of Zorn's lemma.

The recursion picks x_0, then at each step a strict upper bound of the points chosen so far. At omega the points x_n form
a chain, its upper bound gives x_omega, and the climb goes on. The program draws the steps along a rising curve that
flattens, as the ordinals below omega crowd before omega.
"""

import math

from mhb.figlib import FULL, figure

STEPS = [(f"x_{n}", 0.9 * (1 - 0.55 ** n) * 4) for n in range(5)]
STEPS += [(r"x_\omega", 4.3), (r"x_{\omega+1}", 5.1)]
xs = [x for _, x in STEPS]
assert xs == sorted(xs)

ALT = ("Points on a rising path from left to right: x_0, x_1, x_2, x_3, x_4 close together, a gap, then x_omega and "
       "x_omega+1. Each point lies above the ones before it. A dashed line marks that x_omega is an upper bound of "
       "all the x_n, and the caption under the path says each step picks a strict upper bound of the points before "
       "it.")


def y(x):
    return 1.4 * math.sqrt(x / 5.1)


@figure("f3-cho-zorn-proof", size=(FULL * 0.75, 2.0), alt=ALT)
def zorn_proof(c):
    for k, (name, x) in enumerate(STEPS):
        c.point((x, y(x)), r=1.8, color="accent")
        c.label((x, y(x)), name, pos="above left" if k < 5 else "above", size="scriptsize")
        if k:
            px = STEPS[k - 1][1]
            c.polyline([(px, y(px)), (x, y(x))], color="muted", width=0.4, dash="dashed" if k == 5 else "solid")
    c.text((2.5, -0.15), "each step picks a strict upper bound of the points before it", size="scriptsize")
