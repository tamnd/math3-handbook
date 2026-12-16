"""C1, Chapter 11, fig:lmm-roots. The roots of the first characteristic polynomial rho of four 2-step methods,
with the unit circle: AB2 (roots 0 and 1), BDF2 (1/3 and 1), the Milne-Simpson method (-1 and 1) and the explicit
method of order 3 with rho = zeta^2 + 4 zeta - 5 (-5 and 1). The program computes the roots from the coefficients
and checks them against these values."""

import numpy as np

from _lmm import MILNE, UNSTABLE, ab, bdf, roots
from mhb.figlib import FULL, figure

M = (("AB2", ab(2), [0, 1]), ("BDF2", bdf(2), [1 / 3, 1]), ("Milne-Simpson", MILNE, [-1, 1]),
     ("order 3", UNSTABLE, [-5, 1]))
R = {}
for name, m, want in M:
    r = sorted(roots(m), key=lambda z: z.real)
    assert np.allclose(r, sorted(want), atol=1e-12), (name, r)
    R[name] = r

ALT = ("Four panels in two rows, each with the unit circle in the complex plane and the roots of rho as dots. AB2 has "
       "roots at 0 and 1; BDF2 at 1/3 and 1; Milne-Simpson at -1 and 1, both on the circle; the explicit order 3 "
       "method at 1 and at -5, far outside the circle, drawn in the accent colour.")


@figure("c1-lmm-roots", size=(FULL, 3.0), panels=4, cols=2, aspect="equal", alt=ALT)
def plot(*cs):
    for c, (name, m, want) in zip(cs, M):
        x0 = -5.6 if name == "order 3" else -1.4
        c.axes(x0, 1.4, -1.4, 1.4, xlabel="", ylabel="", xticks=[], yticks=[], origin=(0, 0), zero="",
               grid=False, over=0.05)
        c.circle((0, 0), 1, color="muted", width=0.6)
        for z in R[name]:
            out = abs(z) > 1 + 1e-9
            c.point((z.real, z.imag), r=1.8, color="accent" if out else "ink")
            lab = "1/3" if abs(z.real - 1 / 3) < 1e-9 else str(round(z.real))
            c.label((z.real, 0), lab, pos="above" if 0 < z.real < 0.9 else "below left" if z.real < 0.9 else "below right", size="footnotesize",
                    gap=3)
        c.caption = name
