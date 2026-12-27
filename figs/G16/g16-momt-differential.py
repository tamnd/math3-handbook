"""G16, Chapter 5, fig:momt-differential. A level set of mu = pi |z_1|^2 on C^2, in the space p_2 = 0.

The circle acts by t . (z_1, z_2) = (e^{-2 pi i t} z_1, z_2). With the coordinates (q_1, p_1, q_2) the level set
mu = pi is the cylinder over the unit circle. The program asserts that the kernel of d mu at x is the complement of the field of the
action, and that d mu(v) = pi for v of the length 1/2 across the cylinder.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EL, AZ = math.radians(22), math.radians(35)


def omega(v, w):
    """dq_1 ^ dp_1 + dq_2 ^ dp_2 in the order (q_1, p_1, q_2, p_2)."""
    return v[0] * w[1] - v[1] * w[0] + v[2] * w[3] - v[3] * w[2]


def orbit(t, h=0.0):
    z = np.exp(-2j * math.pi * t)
    return np.array([z.real, z.imag, h + 0 * z.real, 0 * z.real])


X0 = orbit(0.0)
FIELD = np.array([0, -2 * math.pi, 0, 0])
V = np.array([0.5, 0, 0, 0])
e = 1e-6
assert np.allclose((orbit(e) - orbit(-e)) / (2 * e), FIELD, atol=1e-5)
mu = lambda x: math.pi * (x[0] ** 2 + x[1] ** 2)
for w in list(np.eye(4)) + [V]:
    d = (mu(X0 + e * w) - mu(X0 - e * w)) / (2 * e)
    assert math.isclose(d, omega(FIELD, w), abs_tol=1e-6)
assert math.isclose(omega(FIELD, V), math.pi)


def flat(p):
    p = np.asarray(p, float)
    x = math.cos(AZ) * p[0] - math.sin(AZ) * p[1]
    y = math.sin(AZ) * p[0] + math.cos(AZ) * p[1]
    return np.array([y, -math.sin(EL) * x + math.cos(EL) * p[2]]).T


ALT = ("Two panels. On the left an upright shaded cylinder. A blue circle with an arrow runs around it at half height "
       "through a dot x on its front, and an orange arrow v points from x out of the cylinder. On the right a vertical "
       "line with the marks 0 and mu(x), and an orange arrow that goes up from mu(x), labeled d mu x (v).")


@figure("g16-momt-differential", size=(5.0, 2.3), panels=2, alt=ALT)
def draw(a, b):
    HI = 0.75
    left, right = np.linspace(-0.25, 0.25, 60), np.linspace(0.25, 0.75, 60)
    ring = lambda s, h: orbit(-(s - AZ / (2 * math.pi)), h)      # the angle 2 pi s is measured from the eye
    f = lambda s, h: flat(ring(s, h))
    a.region(np.concatenate([f(left, -HI), f(left[::-1], HI)]), color="series3", k=0.78)
    a.region(np.concatenate([f(left, HI), f(right, HI)]), color="series3", k=0.9)
    for h in (-HI, HI):
        a.path(f(left, h), color="ink", width=style.VECTOR)
    a.path(f(right, HI), color="ink", width=style.VECTOR)
    a.path(f(right, -HI), color="muted", width=style.CTRL, dash="dashed")
    for s in (-0.25, 0.25):
        a.segment(f(s, -HI), f(s, HI), color="ink", width=style.VECTOR)
    a.path(f(left, 0), color="series1", width=1.4)
    a.path(f(right, 0), color="series1", width=style.CTRL, dash="dashed")
    a.path(f(np.linspace(-0.04, -0.09, 5), 0), color="series1", width=1.4, arrow="->")
    a.path(flat(np.stack([X0, X0 + 1.3 * V], axis=-1)), color="series2", width=1.4, arrow="->")
    a.point(flat(X0), color="ink", r=2.2)
    a.label(flat(X0), "x", pos="above left")
    a.label(flat(X0 + 1.3 * V), "v", pos="below right", color="series2")
    a.view(-1.2, 1.4, -1.15, 1.1)
    k = 0.8 / math.pi
    b.path([(0, -0.95), (0, 1.1)], color="ink", width=style.VECTOR, arrow="->")
    y0, y1 = -0.75, -0.75 + k * math.pi
    for y, s in ((y0, "0"), (y1, r"\mu(x)")):
        b.segment((-0.05, y), (0.05, y), color="ink", width=style.VECTOR)
        b.label((-0.05, y), s, pos="left")
    b.path([(0.0, y1), (0.0, y1 + k * 1.3 * omega(FIELD, V) * 0.75)], color="series2", width=1.8, arrow="->")
    b.point((0, y1), color="ink", r=2.2)
    b.label((0.03, y1 + 0.42), r"d\mu_x(v)", pos="right", color="series2")
    b.view(-1.2, 1.4, -1.15, 1.1)
    a.caption = r"in $M$"
    b.caption = r"in $\mathfrak{g}^*$"
