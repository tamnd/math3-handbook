"""G16, Chapter 5, fig:momt-orthant. The image of C^2 under (pi |z_1|^2, pi |z_2|^2) and three preimages.

The program asserts that z = (sqrt(a_1/pi) e^{is}, sqrt(a_2/pi) e^{it}) goes to a for the three points a, and it finds
the dimension of the preimage as the rank of the derivative in (s, t).
"""

import math

import numpy as np

from mhb.figlib import figure, style

POINTS = (((1.5, 1.2), "series1", 2), ((1.9, 0.0), "series2", 1), ((0.0, 0.0), "series5", 0))
EL = math.radians(50)
BIG, SMALL = 1.0, 0.34


def lift(a, s, t):
    return np.array([math.sqrt(a[0] / math.pi) * np.exp(1j * s), math.sqrt(a[1] / math.pi) * np.exp(1j * t)])


for a, _, dim in POINTS:
    s, t = 0.7, 2.1
    assert np.allclose(math.pi * np.abs(lift(a, s, t)) ** 2, a)
    J = np.stack([1j * lift(a, s, t) * [1, 0], 1j * lift(a, s, t) * [0, 1]])
    assert np.linalg.matrix_rank(np.concatenate([J.real, J.imag], axis=1)) == dim

VIEW = np.array([math.cos(EL), 0.0, math.sin(EL)])


def flat(p):
    return np.array([p[1], -math.sin(EL) * p[0] + math.cos(EL) * p[2]]).T


def torus(u, v):
    r = BIG + SMALL * np.cos(v)
    return np.array([r * np.cos(u), r * np.sin(u), SMALL * np.sin(v) + 0 * u])


def seen(u, v):
    """True where the point of the torus faces the eye and nothing lies in front of it."""
    n = np.array([np.cos(v) * np.cos(u), np.cos(v) * np.sin(u), np.sin(v)])
    if VIEW @ n < 1e-9:
        return False
    q = torus(u, v)[:, None] + VIEW[:, None] * np.linspace(0.02, 3, 600)
    return bool(np.all((np.hypot(q[0], q[1]) - BIG) ** 2 + q[2] ** 2 > SMALL**2))


def rim(sign, n=160):
    """The outline: the ellipse of the core circle, moved by SMALL along its normal."""
    u = np.linspace(0, 2 * math.pi, n, endpoint=False)
    e = np.stack([np.sin(u), -math.sin(EL) * np.cos(u)], axis=-1)
    m = np.stack([math.sin(EL) * np.sin(u), -np.cos(u)], axis=-1)
    return BIG * e + sign * SMALL * m / np.linalg.norm(m, axis=1, keepdims=True)


assert math.sin(EL) ** 2 * BIG > SMALL      # so the inner outline has no cusp

ALT = ("Two panels. The left panel shows a shaded quadrant with two axes and three dots: a blue one inside, an "
       "orange one on the horizontal axis, and a red one at the corner. The right panel shows a blue torus with a "
       "net of circles, an orange circle and a red dot, side by side.")


@figure("g16-momt-orthant", size=(5.1, 2.1), panels=2, alt=ALT)
def draw(a, b):
    a.region([(0, 0), (2.7, 0), (2.7, 2.2), (0, 2.2)], color="series3", k=0.85)
    a.path([(0, 0), (2.95, 0)], color="ink", width=style.VECTOR, arrow="->")
    a.path([(0, 0), (0, 2.45)], color="ink", width=style.VECTOR, arrow="->")
    a.label((2.95, 0), r"\pi|z_1|^2", pos="below", size="footnotesize")
    a.label((0, 2.45), r"\pi|z_2|^2", pos="right", size="footnotesize")
    for p, col, _ in POINTS:
        a.point(p, color=col, r=2.4)
    b.region(rim(1), color="series1", k=0.8)
    b.region(rim(-1), color="white", k=0)
    w = np.linspace(0, 2 * math.pi, 181)
    lines = [(w, 0 * w + v) for v in np.linspace(0, 2 * math.pi, 8, endpoint=False)]
    lines += [(0 * w + u, w) for u in np.linspace(0, 2 * math.pi, 20, endpoint=False)]
    for u, v in lines:
        run = []
        for x, y in zip(u, v):
            if seen(x, y):
                run.append(flat(torus(x, y)))
                continue
            if len(run) > 1:
                b.path(run, color="series1", width=style.GRID)
            run = []
        if len(run) > 1:
            b.path(run, color="series1", width=style.GRID)
    b.path(rim(1), color="series1", width=1.2, closed=True)
    b.path(rim(-1), color="series1", width=1.2, closed=True)
    b.circle((2.15, 0), 0.5, color="series2", width=1.4)
    b.point((3.15, 0), color="series5", r=2.4)
    a.caption = "the image"
    b.caption = "three preimages"
