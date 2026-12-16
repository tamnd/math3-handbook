"""C1, Chapter 4, fig:bap-monic. Two monic polynomials of degree 5 on [-1, 1].

The accent curve is 2^-4 T_5, whose largest absolute value on [-1, 1] is 1/16 = 0.0625, reached at the 6 points
cos(j pi/5). The black curve is the monic polynomial x(x^2 - 1)(x^2 - 1/4) with the 5 equally spaced zeros
-1, -1/2, 0, 1/2, 1, whose largest absolute value is 0.1135. The program checks both
maxima and that both polynomials have leading coefficient 1.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

X = np.linspace(-1, 1, 4001)
CHEB = np.polynomial.chebyshev.cheb2poly([0, 0, 0, 0, 0, 1]) / 16
W = np.poly1d([1, 0, -1.25, 0, 0.25, 0])
assert abs(CHEB[-1] - 1) < 1e-15 and W.coeffs[0] == 1
TV = np.polynomial.polynomial.polyval(X, CHEB)
WV = W(X)
assert abs(np.abs(TV).max() - 1 / 16) < 1e-12 and abs(np.abs(WV).max() - 0.1135) < 1e-4
EXT = np.cos(np.arange(6) * np.pi / 5)

ALT = ("A plot over x from -1 to 1 of two curves of degree 5 that both start with x^5. The accent curve, 2^-4 T_5, "
       "swings evenly between the dashed lines at plus and minus 1/16 and touches them six times. The black curve, "
       "with equally spaced zeros at -1, -1/2, 0, 1/2 and 1, stays small in the middle but swings out to 0.11 near "
       "the two ends.")


@figure("c1-bap-monic", size=(FULL * 0.75, 2.0), aspect="auto", alt=ALT)
def monic(c):
    c.axes(-1, 1, -0.13, 0.13, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1],
           yticks=[-0.1, -0.0625, 0, 0.0625, 0.1], yticklabels=["-0.1", "-1/16", "0", "1/16", "0.1"],
           origin=(-1, -0.13), zero="", over=0.06, grid=True)
    for y in (1 / 16, -1 / 16):
        c.segment((-1, y), (1, y), color="muted", width=style.CONSTR, dash="dashed")
    c.curve([(float(t), float(v)) for t, v in zip(X[::10], WV[::10])], color="ink", width=style.VECTOR)
    c.curve([(float(t), float(v)) for t, v in zip(X[::10], TV[::10])], color="accent", width=style.CURVE)
    for j, x in enumerate(EXT):
        c.point((float(x), (-1) ** j / 16), r=1.4, color="accent")
