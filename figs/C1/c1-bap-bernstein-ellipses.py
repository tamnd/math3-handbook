"""C1, Chapter 4, fig:bap-bernstein-ellipses. Bernstein ellipses E_rho for rho = 1.22, 1.5, 2.

E_rho is the image of the circle |z| = rho under the Joukowski map x = (z + 1/z)/2. Its semi-axes are
(rho + 1/rho)/2 and (rho - 1/rho)/2 and its foci are -1 and 1. The poles +-i/5 of Runge's function 1/(1 + 25x^2)
lie on the ellipse with rho = 0.2 + sqrt(1.04) = 1.2198, the accent one. The program checks the semi-axes, the foci
(the sum of the distances to -1 and 1 is constant on each ellipse) and that the poles lie on the accent ellipse.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure, style

RHOS = [0.2 + math.sqrt(1.04), 1.5, 2.0]
TH = np.linspace(0, 2 * np.pi, 361)


def ellipse(rho):
    z = rho * np.exp(1j * TH)
    return (z + 1 / z) / 2


for rho in RHOS:
    w = ellipse(rho)
    assert abs(np.abs(w.real).max() - (rho + 1 / rho) / 2) < 1e-12
    assert abs(np.abs(w.imag).max() - (rho - 1 / rho) / 2) < 1e-4
    s = np.abs(w - 1) + np.abs(w + 1)
    assert np.allclose(s, rho + 1 / rho)
assert abs((RHOS[0] - 1 / RHOS[0]) / 2 - 0.2) < 1e-12

ALT = ("The complex plane from -1.4 to 1.4 across and -0.8 to 0.8 up. The interval from -1 to 1 on the real axis is "
       "drawn thick. Around it lie three nested ellipses with foci -1 and 1, labelled rho = 1.22, 1.5 and 2 from the "
       "inside out. The inner one, in the accent colour, passes through the two marked poles at i/5 and -i/5.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("c1-bap-bernstein-ellipses", size=(FULL * 0.75, 2.4), aspect="equal", alt=ALT)
def ellipses(c):
    halo_axes(c, -1.4, 1.4, -0.85, 0.85, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-1, 0, 1],
              yticks=[-0.5, 0, 0.5], grid=False)
    for k, rho in enumerate(RHOS):
        w = ellipse(rho)
        acc = k == 0
        c.curve([(float(p.real), float(p.imag)) for p in w], color="accent" if acc else "ink",
                width=style.CURVE if acc else style.VECTOR)
        t = 5 * math.pi / 12
        p = ((rho + 1 / rho) / 2 * math.cos(t), (rho - 1 / rho) / 2 * math.sin(t))
        c.label(p, rf"\rho = {rho:.3g}", pos="above right", size="footnotesize",
                color="accent" if acc else "ink")
    c.segment((-1, 0), (1, 0), color="ink", width=style.CURVE)
    for y in (0.2, -0.2):
        c.point((0.0, y), r=1.6, color="accent")
    c.label((0.0, 0.2), r"i/5", pos="above left", size="footnotesize", color="accent")
