"""N20, Chapter 11, fig:mnsr-opening. A corner with a cut, and the length that the cut saves as a function of the angle.

The program checks the length 2 t sin(theta/2) of the chord and the value 1 of the saved length for 60 degrees.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

THETA, T, FAR = 70, 1.0, 1.7


def ray(deg, r):
    return np.array([r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg))])


def saved(deg):
    return 2 * (1 - math.sin(math.radians(deg) / 2))


A, B, O = ray(0, T), ray(THETA, T), np.zeros(2)
assert math.isclose(np.linalg.norm(A - B), 2 * T * math.sin(math.radians(THETA) / 2))
assert math.isclose(2 * T - np.linalg.norm(A - B), T * saved(THETA)) and math.isclose(saved(60), 1)
xs = np.linspace(0, 180, 181)
assert all(saved(x) > 0 for x in xs[:-1]) and np.all(np.diff([saved(x) for x in xs]) < 0) and abs(saved(180)) < 1e-15
ALT = ("(a) Two rays leave the point 0 with the angle theta between them. The points a and b lie on the rays at the "
       "same distance t from 0. The segment from a to b is dashed, and the set beyond it is shaded. (b) A curve over "
       "the angles from 0 to 180 degrees. It falls from 2 to 0, and at 60 degrees it has the height 1.")


@figure("n20-mnsr-opening", size=(FULL * 0.95, 2.1), panels=2, share=False, ratios=(1, 1.4), alt=ALT)
def draw(a, b):
    p, q = ray(0, FAR), ray(THETA, FAR)
    a.region([A, p, q, B], color="accent", k=0.85)
    a.path([p, O, q], color="ink", width=1.0)
    a.segment(A, B, color="accent", width=1.5, dash="dashed")
    a.angle(O, A, B, r=13)
    a.label(ray(THETA / 2, 0.24), r"\theta", pos=THETA / 2, gap=2)
    a.point(A, "a", pos="below")
    a.point(B, "b", pos="above left")
    a.point(O, "0", pos="below left")
    a.label((T / 2, 0), "t", pos="below", gap=4)
    a.label(B / 2, "t", pos="left", gap=5)
    a.label(ray(THETA / 2, 1.13), "E", pos="center")
    b.aspect = "auto"
    b.axes(0, 3, 0, 2, xlabel=r"\theta", ylabel=r"s(\theta)", xticks=[1, 2, 3],
           xticklabels=[r"60^\circ", r"120^\circ", r"180^\circ"], yticks=[1, 2], over=0.2)
    b.segment((1, 0), (1, 1), color="muted", width=0.5, dash="dashed")
    b.segment((0, 1), (1, 1), color="muted", width=0.5, dash="dashed")
    b.path([(x / 60, saved(x)) for x in xs], color="accent", width=1.4)
    b.point((1, 1))
