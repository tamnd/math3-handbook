"""G7, Chapter 6, fig:pcrv-cubics. Four real cubics y^2 = x^3 + ax + b and the values of 4a^3 + 27b^2.

The curve is drawn over the parts of the x-axis on which the right side is not negative.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

CASES = [(-3, 1, -81), (-3, 3, 135), (-3, 2, 0), (0, 0, 0)]
TOP = 2.7
for a, b, value in CASES:
    assert 4 * a**3 + 27 * b**2 == value


def parts(a, b):
    """The branches as arrays of points. A simple zero e of the right side gives x = e + s^2."""
    if (a, b) == (-3, 2):                               # y^2 = (x - 1)^2 (x + 2), x = t^2 - 2, y = t (t^2 - 3)
        t = np.linspace(-np.sqrt(TOP + 2), np.sqrt(TOP + 2), 121)
        return [(t**2 - 2, t * (t**2 - 3))]
    if (a, b) == (0, 0):
        s = np.linspace(-np.sqrt(TOP), np.sqrt(TOP), 81)
        return [(s**2, s**3)]
    real = sorted(z.real for z in np.roots([1, 0, a, b]) if abs(z.imag) < 1e-9)
    f = lambda x: np.maximum(x**3 + a * x + b, 0)
    s = np.linspace(-1, 1, 81) * np.sqrt(TOP - real[-1])
    x = real[-1] + s**2
    out = [(x, np.sign(s) * np.sqrt(f(x)))]
    if len(real) == 3:                                  # the closed part over [real[0], real[1]]
        th = np.linspace(0, 2 * np.pi, 121)
        x = (real[0] + real[1]) / 2 + (real[1] - real[0]) / 2 * np.cos(th)
        out.append((x, np.sign(np.sin(th)) * np.sqrt(f(x))))
    return out


for a, b, value in CASES:
    assert len(parts(a, b)) == (2 if value < 0 else 1)
    assert all(np.allclose(y**2, x**3 + a * x + b, atol=1e-6) for x, y in parts(a, b))

ALT = ("Four cubic curves that are symmetric in the horizontal axis. The first has a closed part and a part that goes to "
       "infinity. The second is one smooth curve. The third crosses itself, and the fourth has a cusp.")


@figure("g7-pcrv-cubics", size=(FULL, 2.2), panels=4, alt=ALT)
def cubics(*cs):
    for c, (a, b, value) in zip(cs, CASES):
        c.view(-2.4, 2.4, -3.4, 3.4)
        c.line((0, 0), (1, 0), color="muted", width=style.CONSTR)
        c.line((0, 0), (0, 1), color="muted", width=style.CONSTR)
        for x, y in parts(a, b):
            c.path(np.column_stack([x, y]), color="accent", width=style.CURVE)
        if value == 0:
            c.point((1, 0) if a else (0, 0), color="ink")
        c.caption = f"${value}$"
