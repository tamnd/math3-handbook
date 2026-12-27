"""G16, Chapter 12, fig:genf-zero-section. Images of the zero section of the cylinder under a Hamiltonian flow.

H = y^2/2 + c cos 2 pi x + c/3 sin 4 pi x with c = 0.04, by steps of Runge and Kutta. The program asserts that the
integral of y dx over each image is zero, that the first image is a graph and the second is not, and that each image
has the drawn number of common points with the zero section.
"""

import math

import numpy as np

from mhb.figlib import figure, style

TAU = 2 * math.pi
C = 0.04
TIMES = (0.6, 3.0)


def field(z):
    x, y = z
    return np.array([y, C * TAU * np.sin(TAU * x) - C / 3 * 2 * TAU * np.cos(2 * TAU * x)])


def flow(x, t, n=800):
    z = np.array([x, np.zeros_like(x)])
    h = t / n
    for _ in range(n):
        k1 = field(z)
        k2 = field(z + h / 2 * k1)
        k3 = field(z + h / 2 * k2)
        k4 = field(z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return z.T


S = np.linspace(0, 1, 16001)
CURVES = [flow(S, t) for t in TIMES]
ZEROS = []
for w in CURVES:
    assert np.allclose(w[-1] - w[0], [1, 0], atol=1e-9)
    assert abs((np.diff(w[:, 0]) * (w[1:, 1] + w[:-1, 1]) / 2).sum()) < 1e-4
    k = np.nonzero(w[:-1, 1] * w[1:, 1] < 0)[0]
    r = w[k, 1] / (w[k, 1] - w[k + 1, 1])
    ZEROS.append((w[k, 0] + r * (w[k + 1, 0] - w[k, 0])) % 1)
assert (np.diff(CURVES[0][:, 0]) > 0).all() and not (np.diff(CURVES[1][:, 0]) > 0).all()
assert [len(z) for z in ZEROS] == [2, 4]


def pieces(w):
    """The curve on the cylinder, cut at the integers."""
    x, run = w[:, 0], [w[0]]
    cell = math.floor((x[0] + x[1]) / 2)
    for p, q in zip(w[:-1], w[1:]):
        c = math.floor(q[0])
        if c != cell:
            k = max(c, cell)
            m = p + (k - p[0]) / (q[0] - p[0]) * (q - p)
            yield np.array([*run, m]) - [cell, 0]
            run, cell = [m], c
        run.append(q)
    yield np.array(run) - [cell, 0]


ALT = (
    "Two pictures of a cylinder, cut open, with a horizontal black line O and gray sides. (a) A blue curve that "
    "is a graph over the line. It rises to one high hump, then stays below the line, and it meets the line in two "
    "black dots. (b) A long blue curve that turns back several times. It meets the line in four black dots."
)


@figure("g16-genf-zero-section", size=(5.0, 2.2), panels=2, alt=ALT, aspect="auto")
def zero(a, b):
    top = 1.15 * max(np.abs(w[:, 1]).max() for w in CURVES)
    for c, w, zs in zip((a, b), CURVES, ZEROS):
        c.view(-0.06, 1.06, -top, top)
        c.segment((0, 0), (1, 0), color="ink", width=1.0)
        for x in (0, 1):
            c.segment((x, -top), (x, top), color="muted", width=style.AXIS)
        for run in pieces(w):
            if len(run) > 2:
                s = np.append(0, np.cumsum(np.hypot(*np.diff(run / [1, 2 * top], axis=0).T)))
                keep = np.searchsorted(s, np.linspace(0, s[-1], int(150 * s[-1]) + 4))
                c.path(run[np.minimum(keep, len(run) - 1)], color="series1", width=1.3)
        for x in zs:
            c.point((x, 0), r=2.2)
        c.label((0, 0), "O", pos="left", size="footnotesize")
    a.caption = "a short time"
    b.caption = "a longer time"
