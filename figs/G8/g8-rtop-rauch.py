"""G8, Chapter 9, fig:rtop-rauch.

The arc |v| = 1.2 with the angle 1.2 in the tangent plane under the exponential map (a) of the paraboloid z = (x^2 + y^2)/2 at its lowest point,
and (b) of the unit sphere at a point. The point of the paraboloid at the arc length s from the lowest point has the distance r from the axis with
s = (r sqrt(1 + r^2) + arsinh r)/2, solved by bisection. The program checks the lengths 1.2439 and 1.1184.
"""

import math

import numpy as np

from g8lcckit import Scene, grid, sphere
from mhb.figlib import FULL, figure

S = A = 1.2


def axis(s):
    lo, hi = 0.0, s + 1e-9
    for _ in range(60):
        r = (lo + hi) / 2
        lo, hi = (r, hi) if (r * math.sqrt(1 + r * r) + math.asinh(r)) / 2 < s else (lo, r)
    return lo


assert abs(axis(S) - 1.03658) < 1e-5 and abs(A * axis(S) - 1.2439) < 5e-5
assert abs(A * math.sin(S) - 1.1184) < 5e-5 and abs(A * S - 1.44) < 1e-12


def bowl(r, t):
    return np.array([r * math.cos(t), r * math.sin(t), r * r / 2])


ALT = ("On the left a bowl, seen from above, with two lines from its lowest point up the wall and an arc that joins their ends. On the right "
       "the same two lines and the arc on a sphere, seen from above. This arc is a little shorter.")


@figure("g8-rtop-rauch", size=(FULL, 2.4), panels=2, share=True, view=(0, 52), alt=ALT)
def picture(a, b):
    for ax, f, text, w in ((a, lambda s, t: bowl(axis(s), t), "1.2439", 0), (b, sphere, "1.1184", 1)):
        c = Scene(ax)
        if w:
            c.surface(grid(sphere, 0, math.pi, 0, 2 * math.pi, 18, 36), color="light", width=0.05, k=(0.35, 0.95))
        else:
            c.surface(grid(bowl, 0, 1.25, 0, 2 * math.pi, 14, 36), color="light", width=0.05, k=(0.35, 0.95))
        c.draw()
        for t in (-A / 2, A / 2):
            ax.path([f(s, t) for s in np.linspace(0, S, 41)], color="ink", width=1.2)
        ax.path([f(S, t) for t in np.linspace(-A / 2, A / 2, 41)], color="accent", width=1.9)
        ax.point(f(0, 0), "p", pos="above", r=1.7, halo=True)
        ax.label(f(S, 0), text, pos="below", size="footnotesize", gap=4)
