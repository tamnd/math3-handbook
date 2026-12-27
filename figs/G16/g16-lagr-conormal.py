"""G16, Chapter 4, fig:lagr-conormal. Conormal covectors of an ellipse, and the flow of H = |p| for a circle.

(a) At points of the ellipse the two directions of the conormal line, as arrows of length 0.42. The program asserts
that they are zero on the tangent vector. (b) The flow of |p| moves a point x by t p / |p|. For t = 1/2 the unit
circle goes to the circles of radius 3/2 and 1/2, which the program asserts by Runge-Kutta steps.
"""

import math

import numpy as np

from mhb.figlib import figure, style

A, B, LEN, T = 1.5, 0.95, 0.42, 0.5
TAU = 2 * math.pi


def ellipse(s):
    return np.stack([A * np.cos(s), B * np.sin(s)], axis=-1)


def normal(s):
    n = np.stack([np.cos(s) / A, np.sin(s) / B], axis=-1)
    return n / np.hypot(n[..., 0], n[..., 1])[..., None]


s = np.linspace(0, TAU, 400)
assert np.allclose(np.sum(normal(s) * np.stack([-A * np.sin(s), B * np.cos(s)], axis=-1), axis=-1), 0)
# points of the ellipse at equal distances
fine = np.linspace(0, TAU, 20001)
arc = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(ellipse(fine), axis=0).T))])
PTS = np.interp((np.arange(16) + 0.5) / 16 * arc[-1], arc, fine)


def flow(x, p, n=50):
    for _ in range(n):
        x = x + T / n * p / np.hypot(*p)      # the right side for p is 0, since H does not depend on x
    return x


for u in np.arange(12) * TAU / 12:
    e = np.array([math.cos(u), math.sin(u)])
    assert math.isclose(np.hypot(*flow(e, 0.7 * e)), 1.5) and math.isclose(np.hypot(*flow(e, -0.7 * e)), 0.5)

ALT = ("On the left an ellipse. At sixteen of its points a blue arrow points outward and an orange arrow points "
       "inward, both at a right angle to the ellipse. On the right three circles with one center. At twelve points"
       " of the middle circle a blue arrow runs outward to the large blue circle, and an orange arrow runs inward "
       "to the small orange circle.")


@figure("g16-lagr-conormal", size=(5.3, 2.35), panels=2, alt=ALT)
def conormal(a, b):
    a.path(ellipse(s)[:-1], color="ink", width=1.4, closed=True)
    for u in PTS:
        p, n = ellipse(u), normal(u)
        a.arrow(p, p + LEN * n, color="series1", width=0.9)
        a.arrow(p, p - LEN * n, color="series2", width=0.9)
        a.point(p, r=1.3)
    a.label((0.0, B), "K", pos="above", gap=3)
    b.circle((0, 0), 1.5, color="series1", width=1.0)
    b.circle((0, 0), 0.5, color="series2", width=1.0)
    b.circle((0, 0), 1.0, color="ink", width=1.4)
    for u in np.arange(12) * TAU / 12:
        e = np.array([math.cos(u), math.sin(u)])
        b.arrow(e, 1.5 * e, color="series1", width=0.9)
        b.arrow(e, 0.5 * e, color="series2", width=0.9)
        b.point(e, r=1.3)
    a.caption = "conormal directions of a curve"
    b.caption = r"the flow of $|p|$ for the time $\frac12$"
