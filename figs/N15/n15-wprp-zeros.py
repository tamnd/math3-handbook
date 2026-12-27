"""N15, Chapter 7, fig:wprp-zeros. The zeros w of e^w - 1 - w + z in the disc |w| < 1 for 24 points z with |z| = 0.25.

The start value of the Newton iteration is a root of w^2 + 2z = 0. The integral of f'/f over |w| = 1 confirms that there
are exactly two zeros in the disc for each z.
"""

import numpy as np

from mhb.figlib import FULL, figure

Z = 0.25 * np.exp(2j * np.pi * np.arange(24) / 24)
CIRCLE = np.exp(2j * np.pi * np.arange(400) / 400)


def zeros(z):
    out = []
    for w in (np.sqrt(-2 * z + 0j), -np.sqrt(-2 * z + 0j)):
        for _ in range(60):
            w = w - (np.exp(w) - 1 - w + z) / (np.exp(w) - 1)
        out.append(w)
    values = np.exp(CIRCLE) - 1 - CIRCLE + z
    count = np.mean((np.exp(CIRCLE) - 1) / values * CIRCLE)
    assert np.isclose(count, 2) and max(abs(w) for w in out) < 1 and abs(out[0] - out[1]) > 1
    return out


W = [zeros(z) for z in Z]
assert np.allclose(sorted(w.real for w in W[12]), [-0.8012, 0.6327], atol=6e-5)
ALT = ("Two panels. On the left, 24 points z on the circle of radius 0.25: one large dot on the right at 0.25, one ring "
       "on the left at minus 0.25, and small dots. On the right, the unit circle of the w-plane and in it 48 points on "
       "an oval curve around 0. The two rings lie on the real axis, the left one farther from 0, and the two large dots "
       "lie near the imaginary axis, one above and one below.")


@figure("n15-wprp-zeros", size=(FULL, 2.5), panels=2, share=False, alt=ALT)
def draw(a, b):
    for c, r, name in ((a, 0.25, "z"), (b, 1.0, "w")):
        s = 1.25 * r
        c.axes(-s, 1.45 * r, -s, s, xlabel=rf"\operatorname{{Re}} {name}", ylabel=rf"\operatorname{{Im}} {name}",
               xticks=[], yticks=[], over=0.12 * r, zero="")
    a.circle((0, 0), 0.25, color="muted", width=0.5)
    b.circle((0, 0), 1, color="ink", width=0.8)
    for k, (z, ws) in enumerate(zip(Z, W)):
        big = dict(color="accent", r=3.0) if k == 0 else dict(color="accent", r=3.0, hollow=True) if k == 12 else \
            dict(color="ink", r=1.2)
        a.point((z.real, z.imag), **big)
        for w in ws:
            b.point((w.real, w.imag), **big)
    a.label((0.25, 0), "0.25", pos="above right", size="footnotesize", gap=4)
    a.label((-0.25, 0), "-0.25", pos="above left", size="footnotesize", gap=4)
    b.label((1, 0), "1", pos="above right", size="footnotesize", gap=2)
    a.caption = "24 values of $z$"
    b.caption = "two zeros $w$ for each $z$"
