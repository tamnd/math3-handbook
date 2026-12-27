"""D12, Chapter 3, fig:dac-roots-of-unity. The eighth roots of unity and their squares.

Left: the eighth roots w^k = e^(2 pi i k/8), k = 0, ..., 7, on the unit circle. Right: their squares, which are the
four fourth roots of unity; w^k and w^(k+4) = -w^k have the same square w^(2k). The method: the program checks with
complex numbers that each w^k has eighth power 1, that (w^k)^2 = (w^(k+4))^2 = e^(2 pi i k/4) is a fourth root of
unity, that the squares take exactly four values, and that the eight roots add up to 0.
"""

import cmath
import math

from mhb.figlib import FULL, figure, style, tint

W8 = [cmath.exp(2j * math.pi * k / 8) for k in range(8)]
W4 = [cmath.exp(2j * math.pi * k / 4) for k in range(4)]
assert all(abs(w ** 8 - 1) < 1e-12 for w in W8)
for k in range(8):
    assert abs(W8[k] ** 2 - W4[k % 4]) < 1e-12 and abs(W8[(k + 4) % 8] ** 2 - W8[k] ** 2) < 1e-12
assert len({(round((w * w).real, 9), round((w * w).imag, 9)) for w in W8}) == 4
assert abs(sum(W8)) < 1e-12

ALT = ("Two unit circles. On the left, eight dots at equal angles, labelled omega to the power 0 at the point 1, "
       "then omega, omega squared and so on counterclockwise up to omega to the power 7. On the right, four dots at "
       "1, i, -1 and -i, labelled omega to the powers 0, 2, 4 and 6. Each dot on the right is the square of two "
       "opposite dots on the left; a dashed line joins omega and omega to the power 5, which both square to omega "
       "squared; the three dots are in the accent colour.")


def circle(c):
    c.circle((0, 0), 1, color="muted", width=style.CTRL)
    c.segment((-1.35, 0), (1.35, 0), color="light", width=style.GRID)
    c.segment((0, -1.35), (0, 1.35), color="light", width=style.GRID)


@figure("d12-dac-roots-of-unity", size=(FULL * 0.8, 2.0), panels=2, alt=ALT)
def roots(c1, c2):
    circle(c1)
    for k, w in enumerate(W8):
        p = (w.real, w.imag)
        c1.point(p, color="accent" if k in (1, 5) else "ink", r=2.0)
        c1.label(p, r"\omega^{%d}" % k if k else "1", pos=45 * k, size="footnotesize", gap=4)
    circle(c2)
    for k, w in enumerate(W4):
        p = (w.real, w.imag)
        c2.point(p, color="accent" if k == 1 else "ink", r=2.0)
        c2.label(p, r"\omega^{%d}" % (2 * k) if k else "1", pos=90 * k, size="footnotesize", gap=4)
    c2.label((0.0, -1.55), r"(\omega^1)^2 = (\omega^5)^2 = \omega^2 = i", pos="below", size="footnotesize", gap=0)
    c1.label((0.0, -1.55), r"\omega = e^{2\pi i/8}", pos="below", size="footnotesize", gap=0)
    c1.segment((W8[1].real, W8[1].imag), (W8[5].real, W8[5].imag), color="accent", width=style.CTRL,
               dash="dashed")
