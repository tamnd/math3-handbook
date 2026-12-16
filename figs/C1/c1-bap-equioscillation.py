"""C1, Chapter 4, fig:bap-equioscillation. The error of the best approximation of |x| of degree 6 on [-1, 1].

Since |x| is even, its best approximation p of degree 6 is even, p(x) = q(x^2) with q the best approximation of
sqrt(t) of degree 3 on [0, 1] (Section 4.4 shows the evenness). The program runs the Remez algorithm for sqrt(t)
and checks E_6 = 0.045929 and that the error |x| - q(x^2) takes the values +-E_6 with alternating signs at the 9
points 0, +-0.1954, +-0.5726, +-0.8831, +-1, more than the n + 2 = 8 that the alternation theorem asks for.
"""

import numpy as np

from _bap import clenshaw, remez
from mhb.figlib import FULL, figure, style

C, E, MX, REF = remez(np.sqrt, 3, 0.0, 1.0, rel=1e-12)
X = np.linspace(-1, 1, 4001)
ERR = np.abs(X) - clenshaw(C, 2 * X * X - 1)
PTS = np.sort(np.concatenate([-np.sqrt(REF[1:]), np.sqrt(REF)]))
EV = np.abs(PTS) - clenshaw(C, 2 * PTS * PTS - 1)
assert abs(MX - 0.045929) < 1e-6 and abs(np.abs(ERR).max() - MX) < 1e-8
assert len(PTS) == 9 and np.allclose(np.abs(EV), MX, rtol=1e-6)
assert all(EV[i] * EV[i + 1] < 0 for i in range(8))
assert np.allclose(PTS[5:8], [0.1954, 0.5726, 0.8831], atol=1e-4)

ALT = ("A plot over x from -1 to 1 of the error of the best polynomial of degree 6 for |x|. The error is symmetric "
       "about x = 0, has a sharp corner at 0 where it reaches -0.046, and swings between the dashed lines at plus "
       "and minus 0.046. It touches them at nine marked points: 0, the two ends and three points on each side.")


@figure("c1-bap-equioscillation", size=(FULL, 2.0), aspect="auto", alt=ALT)
def equioscillation(c):
    c.axes(-1, 1, -0.06, 0.06, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-0.05, 0, 0.05],
           origin=(-1, -0.06), zero="", over=0.06, grid=True)
    for y in (MX, -MX):
        c.segment((-1, y), (1, y), color="muted", width=style.CONSTR, dash="dashed")
    c.curve([(float(t), float(e)) for t, e in zip(X[::5], ERR[::5])], color="accent", width=style.CURVE)
    for x, e in zip(PTS, EV):
        c.point((float(x), float(e)), r=1.6)
    c.label((1, MX), r"E_6", pos="right", size="footnotesize")
    c.label((1, -MX), r"-E_6", pos="right", size="footnotesize")
