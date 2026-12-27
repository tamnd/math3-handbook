"""N24, Chapter 9, fig:whop-split. The function l(x) = (exp(-|x|) - exp(-|x|/2))/|x| with the transform log sigma.

The program compares the transform of l with log((w^2 + 1/4)/(w^2 + 1)), and the transform of the part on the right with
log((w + i/2)/(w + i)).
"""

import numpy as np

from mhb.figlib import FULL, figure


def ell(x):
    a = np.abs(np.asarray(x, float))
    b = np.where(a < 1e-9, 1.0, a)
    return np.where(a < 1e-9, -0.5, (np.exp(-b) - np.exp(-b / 2)) / b)


X = np.linspace(0, 60, 600001)
for _w in (0.0, 0.5, 3.0):
    _part = np.trapezoid(ell(X) * np.exp(1j * _w * X), X)
    assert np.isclose(_part, np.log((_w + 0.5j) / (_w + 1j)), atol=1e-6)
    assert np.isclose(2 * _part.real, np.log((_w ** 2 + 0.25) / (_w ** 2 + 1)), atol=1e-6)

ALT = ("A curve below the horizontal axis that is symmetric in the vertical axis. It has its lowest value, minus one half, with a "
       "corner at x = 0, and it rises to 0 on both sides. The region on the right between the curve and the axis belongs to log "
       "sigma plus, the region on the left to log sigma minus.")


@figure("n24-whop-split", size=(FULL * 0.95, 1.95), aspect="auto", alt=ALT)
def split(c):
    c.view(-6.6, 6.9, -0.6, 0.12)
    for sign, color, name in ((1, "series1", r"\log \sigma_+"), (-1, "series2", r"\log \sigma_-")):
        pts = [(sign * x, float(ell(x))) for x in np.linspace(0, 6.4, 81)]
        c.region([(0, 0)] + pts + [(sign * 6.4, 0)], color=color)
        c.curve(pts, color=color)
        c.label((sign * 0.85, -0.13), name, pos="center", color=color, size="footnotesize")
        c.label((sign * 2.4, float(ell(2.4))), r"\ell(x)", pos="below right" if sign > 0 else "below left", color=color,
                size="footnotesize")
    c.arrow((-6.5, 0), (6.7, 0), color="ink", width=0.7)
    c.label((6.7, 0), "x", pos="above", size="footnotesize", gap=3)
    c.segment((0, -0.58), (0, 0.06), color="ink", width=0.8, dash="dashed")
    c.label((0, 0.06), "0", pos="right", size="scriptsize", gap=3)
    c.label((0, -0.53), r"-\frac12", pos="right", size="footnotesize", gap=3)
    for x in (-6, -4, -2, 2, 4, 6):
        c.tick((x, 0))
        c.label((x, 0), str(x), pos="above", size="scriptsize", gap=3)
