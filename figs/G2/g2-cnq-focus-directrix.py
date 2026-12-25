"""G2, Chapter 6, fig:cnq-focus-directrix. The conic |PF| = e d(P, l) for e = 1/2, 1 and 2.

The directrix d is the line x = 0 and the focus is F = (1, 0). Then (x - 1)^2 + y^2 = e^2 x^2, the conic with
coefficients (1 - e^2, 0, 1, -1, 0, 1). For each e the program marks a point P of the conic and its foot D on l, and
checks |PF| = e |PD|.
"""

import numpy as np
from cnqkit import trace

from mhb.figlib import FULL, figure, style

BOX = (-2.3, 2.5, -1.7, 1.7)
F = np.array([1.0, 0.0])
CASES = [(0.5, "1/2", 1.6), (1.0, "1", 1.0), (2.0, "2", 0.6)]


def conic(e):
    return (1 - e * e, 0, 1, -1, 0, 1)


def point(e, x):
    """The point of the conic with abscissa x above the axis."""
    y = np.sqrt(e * e * x * x - (x - 1) ** 2)
    P = np.array([x, y])
    assert abs(np.linalg.norm(P - F) - e * abs(x)) < 1e-12
    return P


ALT = ("Three panels, each with a vertical line d, a focus F to its right and a curve. A point P on the curve is "
       "joined to F and to its foot D on d. Left, ratio 1/2: a closed oval around F. Middle, ratio 1: an open curve "
       "around F. Right, ratio 2: a curve with two branches, one around F and one on the other side of d.")


@figure("g2-cnq-focus-directrix", size=(FULL, 1.95), panels=3, share=True, alt=ALT)
def focus_directrix(*cvs):
    for cv, (e, name, x) in zip(cvs, CASES):
        cv.view(*BOX)
        cv.segment((0, BOX[2]), (0, BOX[3]), color="muted", width=style.VECTOR)
        cv.label((0, BOX[2] + 0.2), r"d", pos="left")
        for piece in trace(conic(e), BOX):
            cv.curve(piece)
        P = point(e, x)
        D = np.array([0.0, P[1]])
        cv.segment(P, F, color="ink")
        cv.segment(P, D, color="ink", dash="dashed")
        cv.right_angle(D, P, (0, 0), s=4)
        cv.point(F, "F", pos="below right")
        cv.point(P, "P", pos="above left" if e == 1 else "above right", halo=True)
        cv.point(D, "D", pos="left")
        cv.caption = f"$e = {name}$"
