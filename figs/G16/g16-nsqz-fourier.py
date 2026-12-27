"""G16, Chapter 10, fig:nsqz-fourier. The loops exp(-2 pi i k t) for k = 1, -1 and 2 with the integral of p dq.

The program asserts the three integrals. The double circle for k = 2 is drawn as two circles of slightly different size.
"""

import math

import numpy as np

from mhb.figlib import figure

loop = lambda k, t: np.stack([np.cos(2 * math.pi * k * t), -np.sin(2 * math.pi * k * t)], axis=-1)


def action(k, n=20000):
    z = loop(k, np.linspace(0, 1, n + 1))
    return float(np.sum((z[1:, 1] + z[:-1, 1]) / 2 * np.diff(z[:, 0])))


ACTIONS = {1: r"\pi", -1: r"-\pi", 2: r"2\pi"}
for k in ACTIONS:
    assert math.isclose(action(k), math.pi * k, rel_tol=1e-6)

ALT = ("Three panels, each with a circle around the origin, arrowheads on it and three dots. In the first the arrows run "
       "clockwise, and the dots lie on the right, at the lower right and at the bottom. In the second the arrows run the "
       "other way, and the dots lie on the right, at the upper right and at the top. In the third there are two circles "
       "close together with clockwise arrows, and the dots lie on the right, at the bottom and on the left.")


@figure("g16-nsqz-fourier", size=(5.2, 2.2), panels=3, share=True, alt=ALT)
def draw(*panels):
    for c, (k, name), col in zip(panels, ACTIONS.items(), ("series1", "series2", "series3")):
        c.axes(-1, 1, -1, 1, xlabel="q", ylabel="p", xticks=(), yticks=(), zero="", over=0.45)
        for r in ((1.0,) if abs(k) == 1 else (0.94, 1.06)):
            c.circle((0, 0), r, color=col, width=1.2)
            for t0 in (0.45, 0.8) if abs(k) == 1 else (0.2, 0.42):
                p, q = r * loop(k, np.array([t0, t0 + 0.012]))
                c.arrow(p, q, color=col, width=1.2)
        for t0 in (0, 0.125, 0.25):
            c.point(loop(k, np.array(t0)), color="ink", r=2.2)
        c.label((0, -1.62), rf"k = {k}, \quad \int p\,dq = {name}", pos="center", size="footnotesize")
        c.view(-1.5, 1.75, -1.85, 1.75)
