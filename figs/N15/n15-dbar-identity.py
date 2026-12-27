"""N15, Chapter 5, fig:dbar-identity. The four terms of the basic identity as two bars of the same length.

The lengths are those of the form a bar(z_2) d bar(z_1) + b bar(z_1) d bar(z_2) with a = 1 and b = exp(i pi / 3), where
the four integrals are pi^2 times the terms of |a + b|^2 + |a - b|^2 = 2 |a|^2 + 2 |b|^2.
"""

import numpy as np

from mhb.figlib import WIDE, figure, tint

A, B = 1.0, np.exp(1j * np.pi / 3)
UP = (abs(A + B) ** 2, abs(A - B) ** 2)
LOW = (abs(A) ** 2 + abs(B) ** 2, abs(A) ** 2 + abs(B) ** 2)
assert np.allclose(UP, (3, 1)) and np.allclose(LOW, (2, 2)) and np.isclose(sum(UP), sum(LOW))
UPPER = (r"\int \big\lvert \sum_j \delta_j f_j \big\rvert^2 e^{-\varphi}",
         r"\int \lvert \bar\partial f \rvert^2 e^{-\varphi}")
LOWER = (r"\sum_{j,k} \int \lvert \bar\partial_k f_j \rvert^2 e^{-\varphi}",
         r"\int L_\varphi(z; f) \, e^{-\varphi}")

ALT = ("Two horizontal bars of the same length, one above the other, each with two parts. Upper bar: a long part for the "
       "sum of the terms delta_j f_j and a short part for the derivative of f. Lower bar: a part for all "
       "derivatives of the coefficients and a filled part for the Levi form.")


@figure("n15-dbar-identity", size=(WIDE * 0.9, 1.35), aspect="auto", alt=ALT)
def identity(c):
    c.view(-0.03, 4.03, -0.05, 2.35)
    for y, parts, names in ((1.3, UP, UPPER), (0, LOW, LOWER)):
        x = 0.0
        for k, (w, s) in enumerate(zip(parts, names)):
            fill = tint("accent", 0.72) if y == 0 and k == 1 else tint("accent", 0.93)
            c.path([(x, y), (x + w, y), (x + w, y + 1), (x, y + 1)], color="ink", width=0.9, closed=True, fill=fill)
            c.label((x + w / 2, y + 0.5), s, pos="center", size="footnotesize")
            x += w
    for x in (0, 4):
        c.path([(x, 1), (x, 1.3)], color="muted", width=0.6, dash="dashed")
