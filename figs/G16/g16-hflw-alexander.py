"""G16, Chapter 3, fig:hflw-alexander. The images of the unit disc under phi(tz)/t for four values of t.

Here phi(q, p) = (q + P/2, P) with P = p + q^2/2. So phi(tz)/t = (q + P/2, P) with P = p + tq^2/2. The program asserts
this formula, that the area of each image is pi, and that the map at t = 0 is the derivative of phi at 0.
"""

import math

import numpy as np

from mhb.figlib import figure, style

TIMES = (1.0, 2 / 3, 1 / 3, 0.0)


def phi(z):
    z = np.asarray(z, float)
    P = z[..., 1] + z[..., 0] ** 2 / 2
    return np.stack([z[..., 0] + P / 2, P], axis=-1)


def small(t, z):
    z = np.asarray(z, float)
    P = z[..., 1] + t * z[..., 0] ** 2 / 2
    return np.stack([z[..., 0] + P / 2, P], axis=-1)


S = np.linspace(0, 2 * math.pi, 241)
CIRCLE = np.stack([np.cos(S), np.sin(S)], axis=1)
for t in TIMES:
    if t > 0:
        assert np.allclose(small(t, CIRCLE), phi(t * CIRCLE) / t, atol=1e-12)
    w = small(t, np.stack([np.cos(np.linspace(0, 2 * math.pi, 4001)), np.sin(np.linspace(0, 2 * math.pi, 4001))], 1))
    area = np.sum(w[:-1, 0] * w[1:, 1] - w[1:, 0] * w[:-1, 1]) / 2
    assert math.isclose(area, math.pi, abs_tol=1e-5)
e = 1e-6
D = np.array([(phi([e, 0]) - phi([-e, 0])) / (2 * e), (phi([0, e]) - phi([0, -e])) / (2 * e)]).T
assert np.allclose(D @ CIRCLE.T, small(0, CIRCLE).T, atol=1e-9)

ALT = ("Four panels with a shaded shape, curves for four circles and lines for twelve rays, and one orange "
       "sector. In the first panel, for t = 1, the shape has a flat top and a sharp upper right end, and the rays "
       "are curved. In the next two panels the shape comes closer to an ellipse. In the last one, for t = 0, it "
       "is an oblique ellipse, and the rays are straight.")


@figure("g16-hflw-alexander", size=(5.3, 1.6), panels=4, alt=ALT)
def alexander(*cs):
    for c, t, name in zip(cs, TIMES, ("$t = 1$", r"$t = \frac23$", r"$t = \frac13$", "$t = 0$")):
        c.view(-1.2, 1.35, -1.08, 1.08)
        c.region(small(t, CIRCLE), color="series1", k=0.85)
        s = np.linspace(0, math.pi / 6, 20)
        wedge = [(0, 0)] + [(r, 0) for r in np.linspace(0.1, 1, 10)] + list(zip(np.cos(s), np.sin(s)))
        wedge += [(r * math.cos(math.pi / 6), r * math.sin(math.pi / 6)) for r in np.linspace(1, 0.1, 10)]
        c.region(small(t, np.array(wedge)), color="series2", k=0.5)
        for r in (0.25, 0.5, 0.75):
            c.path(small(t, r * CIRCLE), color="series1", width=0.6)
        for a in np.arange(12) * math.pi / 6:
            ray = np.outer(np.linspace(0, 1, 30), [math.cos(a), math.sin(a)])
            c.path(small(t, ray), color="muted", width=0.5)
        c.path(small(t, CIRCLE), color="series1", width=style.CURVE)
        c.point((0, 0), r=1.4)
        c.caption = name
