"""G12, Chapter 9, fig:wint-opening.

The traces of 500 random matrices of U(2) and of U(3), with the circles of radius n and of radius 1.

The program checks that each trace has an absolute value of at most n, and that the mean of |tr g|^2 over 40000 matrices
is near 1 for both groups.
"""

import numpy as np

from _wint import random_unitary
from mhb.figlib import FULL, figure

rng = np.random.default_rng(9)
PTS = {}
for n in (2, 3):
    t = np.array([np.trace(random_unitary(rng, n)) for _ in range(500)])
    assert abs(t).max() <= n
    PTS[n] = np.stack([t.real, t.imag], axis=1)
    z = rng.standard_normal((40000, n, n)) + 1j * rng.standard_normal((40000, n, n))
    q, r = np.linalg.qr(z)
    d = np.diagonal(r, axis1=1, axis2=2)
    s = (np.diagonal(q, axis1=1, axis2=2) * d / abs(d)).sum(axis=1)
    assert abs((abs(s) ** 2).mean() - 1) < 0.03
ALT = ("Two disks with 500 dots each and a small circle inside. In both disks most of the dots lie near the center, and in "
       "the second disk the outer part is almost empty.")


@figure("g12-wint-opening", size=(FULL, 2.8), panels=2, share=False, alt=ALT)
def picture(l, r):
    for c, n in ((l, 2), (r, 3)):
        c.circle((0, 0), n, color="ink", width=1.0)
        c.circle((0, 0), 1, color="ink", width=0.8, layer=4)
        for p in PTS[n]:
            c.point(p, color="accent", r=0.8)
        c.caption = f"$U({n})$"
