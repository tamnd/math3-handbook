"""G7, Chapter 6, fig:pcrv-lowest. The curve y^2 = x^3 + x^2 near the origin, enlarged by the factors 1, 4 and 16.

A point (x, y) of the curve is drawn at (kx, ky). The program checks how far the curve is from the lines y = x and
y = -x in the window: the distance is at most (3/4)/k.
"""

import numpy as np

from mhb.figlib import FULL, figure, style

R = 1.2
FACTORS = [1, 4, 16]


def enlarged(k):
    """The parts of the curve in the window, in the coordinates X = kx, Y = ky. The curve is (t^2 - 1, t(t^2 - 1))."""
    top = np.sqrt(1 + R / k)
    low = np.sqrt(max(0.0, 1 - R / k))
    pieces = [np.linspace(-top, top, 121)] if low == 0 else [np.linspace(low, top, 41), np.linspace(-top, -low, 41)]
    return [np.column_stack([k * (t**2 - 1), k * t * (t**2 - 1)]) for t in pieces]


for k in FACTORS:
    for piece in enlarged(k):
        X, Y = piece[:, 0], piece[:, 1]
        assert np.allclose((Y / k)**2, (X / k)**3 + (X / k)**2)
        if k > 1:
            assert np.all(np.abs(np.abs(Y) - np.abs(X)) <= 0.75 / k * R**2)

ALT = ("Three pictures of the same curve near its crossing point, each four times larger than the one before. The two "
       "dashed diagonals come closer and closer to the curve, and in the last picture they almost cover it.")


@figure("g7-pcrv-lowest", size=(FULL, 1.9), panels=3, alt=ALT)
def lowest(*cs):
    for c, k in zip(cs, FACTORS):
        c.view(-R, R, -R, R)
        for piece in enlarged(k):
            c.path(piece, color="accent", width=style.CURVE)
        for a in (1, -1):
            c.line((0, 0), (1, a), color="ink", width=0.8, dash="dashed")
        c.point((0, 0), color="ink")
        c.caption = rf"$\times {k}$"
