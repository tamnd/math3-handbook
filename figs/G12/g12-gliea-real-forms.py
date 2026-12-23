"""G12, Chapter 1, fig:gliea-real-forms.

The level sets of the Killing form in the coordinates x, y, z. (a) su(2): kappa = -8 is the unit sphere. (b) sl(2, R):
kappa = 8 is x^2 + y^2 - z^2 = 1, kappa = -8 is x^2 + y^2 - z^2 = -1, and kappa = 0 is the cone. The front quarter of (b)
is cut away.

The program computes the Killing form tr(ad X ad Y) from the brackets of the matrices, and checks the two formulas and
the points of the surfaces.
"""

import math

import numpy as np

from g12glieakit import Scene
from mhb.figlib import FULL, figure

SU = [np.array(m, complex) for m in ([[1j, 0], [0, -1j]], [[0, 1], [-1, 0]], [[0, 1j], [1j, 0]])]
SL = [np.array(m, complex) for m in ([[1, 0], [0, -1]], [[0, 1], [1, 0]], [[0, 1], [-1, 0]])]


def killing(basis):
    m = np.array([b.ravel() for b in basis]).T
    ad = []
    for x in basis:
        cols = [np.linalg.lstsq(m, (x @ y - y @ x).ravel(), rcond=None)[0] for y in basis]
        ad.append(np.array(cols).T)
    return np.array([[np.trace(p @ q) for q in ad] for p in ad]).real


assert np.allclose(killing(SU), np.diag([-8, -8, -8])) and np.allclose(killing(SL), np.diag([8, 8, -8]))
TOP = 1.75


def one(z, t):
    r = math.sqrt(1 + z * z)
    return np.array([r * math.cos(t), r * math.sin(t), z])


def cone(z, t):
    return np.array([abs(z) * math.cos(t), abs(z) * math.sin(t), z])


def two(z, t):
    r = math.sqrt(max(z * z - 1, 0))
    return np.array([r * math.cos(t), r * math.sin(t), z])


for z in (-1.7, -1.2, 1.0, 1.5):
    for t in (0.0, 1.0, 4.0):
        for f, k in ((one, 8), (cone, 0), (two, -8)):
            v = f(z, t)
            assert abs(v @ killing(SL) @ v - k) < 1e-9
EYE = -60.0
BACK = math.radians(EYE + 180)
CUT0, CUT1 = math.radians(EYE + 45), math.radians(EYE + 315)
ALT = ("On the left a sphere. On the right three nested surfaces around a vertical axis with the front quarter cut away: "
       "a hyperboloid with one sheet outside, a double cone inside it, and two bowls inside the cone, one above and one "
       "below.")


@figure("g12-gliea-real-forms", size=(FULL, 2.9), panels=2, ratios=(0.8, 1.2), view=(EYE, 16), alt=ALT)
def real_forms(a, b):
    s = Scene(a)
    s.surface(lambda p, t: np.array([math.sin(p) * math.cos(t), math.sin(p) * math.sin(t), math.cos(p)]),
              np.linspace(0, math.pi, 13), np.linspace(0, 2 * math.pi, 25), "accent", k=(0.5, 0.92))
    s.draw()
    a.path([(0, 0, 1), (0, 0, TOP)], color="ink", width=0.5, arrow="->")
    a.label((0, 0, TOP), "z", pos="right", gap=3)
    a.label((0, 0, -1), r"\kappa = -8", pos="below", gap=5)
    s = Scene(b)
    ts = np.linspace(CUT0, CUT1, 22)
    zs = np.linspace(-TOP, TOP, 13)
    s.surface(one, zs, ts, "light", k=(0.0, 0.75))
    s.surface(cone, zs, ts, "ink", k=(0.55, 0.9))
    for sign in (1, -1):
        s.surface(lambda u, t: two(sign * math.cosh(u), t), np.linspace(0, math.acosh(TOP), 6), ts, "accent",
                  k=(0.3, 0.85))
    for t in (CUT0, CUT1):
        s.curve([one(z, t) for z in np.linspace(-TOP, TOP, 31)], bias=0.5, color="ink", width=1.0)
        s.curve([cone(z, t) for z in np.linspace(-TOP, TOP, 15)], bias=0.5, color="ink", width=1.0)
        for sign in (1, -1):
            s.curve([two(sign * math.cosh(u), t) for u in np.linspace(0, math.acosh(TOP), 15)], bias=0.5,
                    color="accent", width=1.4)
    s.draw()
    right = np.array([math.cos(math.radians(EYE + 90)), math.sin(math.radians(EYE + 90)), 0.0])
    b.path([(0, 0, TOP), (0, 0, TOP + 1.0)], color="ink", width=0.5, arrow="->")
    b.label((0, 0, TOP + 1.0), "z", pos="right", gap=3)
    b.label(right * 1.15, r"\kappa = 8", pos="right", gap=5)
    b.label(two(-TOP, 0) * np.array([0, 0, 1]), r"\kappa = -8", pos="below", gap=16, color="accent")
    up = np.array([0, 0, 1.0])
    for p, x, name, color in ((two(TOP, BACK + 0.8), -1.4, r"\kappa = -8", "accent"),
                              (cone(TOP, BACK - 0.7), 1.4, r"\kappa = 0", "ink")):
        tip = x * right + (TOP + 0.95) * up
        b.path([p, tip], color="muted", width=0.5)
        b.label(tip, name, pos="above", gap=3, color=color)
