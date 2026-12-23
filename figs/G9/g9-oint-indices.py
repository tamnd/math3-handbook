"""G9, Chapter 4, fig:oint-indices. Six plane fields with an isolated zero of index -2, -1, 0, 1, 2 and 3.

The fields are conj(z)^2, conj(z), (x^2, y), z, z^2 and z^3. The program counts the turns of the field on two circles
around the zero.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

FIELDS = [(-2, r"\overline{z}^{\,2}", lambda z: z.conjugate() ** 2), (-1, r"\overline{z}", lambda z: z.conjugate()),
          (0, r"(x^2,\, y)", lambda z: complex(z.real ** 2, z.imag)), (1, "z", lambda z: z),
          (2, "z^2", lambda z: z * z), (3, "z^3", lambda z: z ** 3)]


def turns(v, r):
    w = [v(r * cmath.exp(1j * t)) for t in np.linspace(0, 2 * math.pi, 721)]
    return sum(cmath.phase(b / a) for a, b in zip(w, w[1:])) / (2 * math.pi)


for m, _, v in FIELDS:
    assert np.allclose(turns(v, 1.0), m) and np.allclose(turns(v, 0.1), m)

ALT = ("Six panels with small arrows around a marked point. When you go round the point once, the arrows turn twice backwards, "
       "once backwards, not at all, once, twice and three times.")


@figure("g9-oint-indices", size=(FULL, 3.6), panels=6, cols=3, alt=ALT)
def indices(*panels):
    for ax, (m, name, v) in zip(panels, FIELDS):
        ax.view(-1.25, 1.25, -1.72, 1.2)
        ax.circle((0, 0), 1.0, color="light", width=0.6)
        for r, n in ((1.0, 16), (0.64, 11), (0.32, 6)):
            for k in range(n):
                z = r * cmath.exp(2j * math.pi * k / n)
                w = v(z)
                w = 0.25 * w / abs(w)
                p, q = z - w / 2, z + w / 2
                ax.arrow((p.real, p.imag), (q.real, q.imag), color="series1", width=0.8)
        ax.point((0, 0), color="ink", r=1.8)
        ax.label((0, -1.5), name + r"\,:\ " + str(m), pos="center")
