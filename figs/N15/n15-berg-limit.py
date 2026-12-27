"""N15, Chapter 11, fig:berg-limit. The product of the kernel and the third power of the distance.

The program checks the three limits and the values for d = 0.1 from the text.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def ball(d):
    return 2 / (np.pi ** 2 * (2 - d) ** 3)


def ellipsoid(x, y):
    s = np.sqrt(1 - x)
    return (3 * s - y) / (2 * np.pi ** 2 * s ** 3 * (s - y) ** 3)


def strong(d):
    return d ** 3 * ellipsoid(0.0, (1 - d) ** 2)


def flat(d):
    return d ** 3 * ellipsoid((1 - d) ** 2, 0.0)


LIMITS = (1 / (4 * np.pi ** 2), 1 / (8 * np.pi ** 2), 0.0)
for f, value in zip((ball, strong), LIMITS):
    assert np.isclose(f(1e-4), value, rtol=1e-3)
assert flat(1e-8) < 1e-4
assert np.isclose(ball(0.1), 0.02954, atol=1e-5) and np.isclose(strong(0.1), 0.01618, atol=1e-5)
assert np.isclose(LIMITS[0], 0.02533, atol=1e-5) and np.isclose(LIMITS[1], 0.01267, atol=1e-5)

ALT = ("A chart with d from 0 to 0.3. Three rising curves start at dots on the vertical axis. The highest one starts at "
       "0.025 and has the name ball. The middle one starts at 0.013, for the point (0, 1). The dashed lowest one starts at "
       "0, steeply, for the point (1, 0). It comes near to the middle curve on the right.")


@figure("n15-berg-limit", size=(WIDE * 0.75, 2.4), aspect="auto", alt=ALT)
def limit(c):
    c.view(-0.03, 0.4, -0.005, 0.052)
    c.arrow((0, 0), (0.33, 0), color="ink", width=0.5)
    c.arrow((0, 0), (0, 0.045), color="ink", width=0.5)
    c.label((0.33, 0), "d", pos="right", gap=3)
    c.label((0, 0.045), "d^3 K", pos="above", gap=2)
    for x in (0.1, 0.2, 0.3):
        c.tick((x, 0), (0, 1))
        c.label((x, 0), f"{x:g}", pos="below", size="footnotesize", gap=2.6)
    for y in (0.01, 0.02, 0.03, 0.04):
        c.tick((0, y), (1, 0))
        c.label((0, y), f"{y:g}", pos="left", size="footnotesize", gap=2.6)
    d = np.linspace(0.001, 0.29, 120)
    c.path(np.column_stack([d, ball(d)]), color="ink", width=1.3)
    c.path(np.column_stack([d, strong(d)]), color="accent", width=1.3)
    e = np.linspace(0, 1, 160) ** 2 * 0.29
    v = np.array([flat(x) if x > 0 else 0.0 for x in e])
    c.path(np.column_stack([e, v]), color="accent", width=1.3, dash="dashed")
    for value in LIMITS:
        c.point((0, value), r=2.0)
    c.text((0.29, ball(0.29)), "ball", pos="right", size="footnotesize", gap=4)
    c.label((0.29, strong(0.29)), "(0, 1)", pos="above right", size="footnotesize", gap=3, color="accent")
    c.label((0.29, flat(0.29)), "(1, 0)", pos="below right", size="footnotesize", gap=3, color="accent")
