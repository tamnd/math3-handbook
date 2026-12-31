"""C24, Chapter 1, fig:fbck-roots. The roots of p_t in the proof of Routh's step, for p = s^4 + 2s^3 + 3s^2 + 4s + 1.

Here a_0 / a_1 = 1/2 and s O(s) = 2s^4 + 4s^2, so p_t = (1 - t)s^4 + 2s^3 + (3 - 2t)s^2 + 4s + 1 and
q = p_1 = 2s^3 + s^2 + 4s + 1. The program follows the four roots for t from 0 to 0.9995 by matching each root with
the nearest root of the step before. It checks the roots of p that the text gives, that no path comes near the
imaginary axis, that three paths end near the roots of q, and that the fourth runs to -infinity on the real axis.
"""

import numpy as np

from mhb.figlib import FULL, figure


def roots(t):
    return np.roots([1 - t, 2, 3 - 2 * t, 4, 1])


P0 = sorted(roots(0.0), key=lambda z: (z.real, z.imag))
assert np.allclose(P0, [-1.48726, -0.30921, -0.10176 - 1.47110j, -0.10176 + 1.47110j], atol=1e-5)
Q = np.roots([2, 1, 4, 1])

TS = np.concatenate([np.linspace(0, 0.99, 3000), 1 - np.logspace(-2, np.log10(5e-4), 600)[1:]])
paths = [[z] for z in roots(0.0)]
for t in TS[1:]:
    new = list(roots(t))
    for path in paths:
        k = int(np.argmin([abs(z - path[-1]) for z in new]))
        path.append(new.pop(k))
paths = [np.array(p) for p in paths]
assert min(abs(p.real).min() for p in paths) > 0.09          # no path meets the imaginary axis
far = [p for p in paths if abs(p[-1]) > 100]
near = [p for p in paths if abs(p[-1]) <= 100]
assert len(far) == 1 and abs(far[0].imag).max() < 1e-9 and far[0][-1].real < -1000
assert len(near) == 3 and all(min(abs(p[-1] - z) for z in Q) < 1e-3 for p in near)
assert all(p.real.max() < 0 for p in paths)

XMIN = -4.4
ALT = ("The complex plane with the real part across from -4.4 to 1 and the imaginary part up from -2 to 2. Four dots "
       "mark the roots of p: two at -0.10 plus or minus 1.47 i, and two on the real axis at -0.31 and -1.49. Short "
       "paths take the complex pair to rings at -0.12 plus or minus 1.39 i and the root at -0.31 to a ring at -0.26. "
       "The root at -1.49 runs left along the real axis, with an arrow toward minus infinity. No path touches the "
       "imaginary axis. A small shaded box around the upper pair is enlarged in a right panel, where the path from the "
       "dot to the ring runs down and to the left, away from the line Re s = 0.")


@figure("c24-fbck-roots", size=(FULL, 2.8), panels=2, share=False, ratios=(1.7, 1), aspect="auto", alt=ALT)
def routh(left, right):
    left.view(XMIN - 0.3, 1.2, -2.2, 2.25)
    left.axes(XMIN, 1.0, -2.0, 2.0, xlabel=r"\operatorname{Re} s", ylabel=r"\operatorname{Im} s",
              xticks=[-4, -3, -2, -1], yticks=[-1, 1], zero="")
    for p in near:
        left.curve([(z.real, z.imag) for z in p], color="accent")
    left.arrow((far[0][0].real, 0), (XMIN + 0.1, 0), color="accent", width=1.2)
    left.label((XMIN + 0.15, 0), r"-\infty", pos="above", color="accent")
    for z in P0:
        left.point((z.real, z.imag))
    for z in Q:
        left.point((z.real, z.imag), hollow=True, r=2.2, color="accent")
    left.region([(-0.23, 1.22), (0.06, 1.22), (0.06, 1.62), (-0.23, 1.62)], color="muted")
    right.view(-0.23, 0.06, 1.22, 1.62)
    right.axes(-0.18, 0.02, 1.27, 1.55, xlabel=r"\operatorname{Re} s", ylabel=r"\operatorname{Im} s",
               xticks=[-0.1, 0], xticklabels=["-0.1", "0"], yticks=[1.3, 1.4, 1.5],
               yticklabels=["1.3", "1.4", "1.5"], origin=(-0.18, 1.27), zero="", over=0.02)
    right.segment((0, 1.27), (0, 1.55), color="ink", width=0.8)
    up = [p for p in near if p[0].imag > 0.5][0]
    right.curve([(z.real, z.imag) for z in up], color="accent")
    right.point((up[0].real, up[0].imag))
    right.point((up[-1].real, up[-1].imag), hollow=True, r=2.2, color="accent")
