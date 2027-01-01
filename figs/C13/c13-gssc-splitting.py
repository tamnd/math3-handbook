"""C13, Chapter 6, fig:gssc-splitting. A diagram of one step of the split chain of Section 6.4: from a state x in C
the coin Y_n chooses nu (probability eps) or the residual kernel R(x, .) (probability 1 - eps); from a state off C the
coin is 0 and the step uses P(x, .); after the step a new coin is tossed. Checked: the two probabilities out of C add
up to 1, and for the AR(1) chain with rho = 0.9 and C = [-1, 1] the mixture eps nu + (1 - eps) R(x, .) has the
density p(x, .) at x = 0.7 on a grid (the residual density is computed from its formula)."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import WIDE, figure, style  # noqa: E402

import math  # noqa: E402

import numpy as np  # noqa: E402

RHO = 0.9
S = math.sqrt(1 - RHO * RHO)
EPS = math.erfc(RHO / S / math.sqrt(2))


def p(x, y):
    return np.exp(-(y - RHO * x) ** 2 / (2 * S * S)) / (S * math.sqrt(2 * math.pi))


def g(y):
    return p(0, np.abs(y) + RHO)


Y = np.linspace(-4, 4, 801)
NU = g(Y) / EPS
RES = (p(0.7, Y) - g(Y)) / (1 - EPS)
assert np.all(RES >= -1e-15)
assert np.allclose(EPS * NU + (1 - EPS) * RES, p(0.7, Y))
assert abs(EPS + (1 - EPS) - 1) < 1e-15

ALT = ("A diagram with two rows. Top row: a box 'X_n = x in C' with two arrows, one marked epsilon to the box "
       "'Y_n = 1, draw X_{n+1} from nu', one marked 1 minus epsilon to the box 'Y_n = 0, draw X_{n+1} from R(x, .)'. "
       "Bottom row: a box 'X_n = x not in C' with one arrow to the box 'Y_n = 0, draw X_{n+1} from P(x, .)'. "
       "A note at the right says that a new coin Y_{n+1} is tossed if X_{n+1} is in C.")


def box(c, x0, y0, x1, y1, text):
    c.rounded_rect(x0, y0, x1, y1, 0.15, color="ink", width=style.CTRL)
    c.label(((x0 + x1) / 2, (y0 + y1) / 2), text, pos="center", math=False, size="footnotesize")


@figure("c13-gssc-splitting", size=(WIDE, 2.2), alt=ALT)
def draw(c):
    box(c, 0, 2.0, 2.4, 2.8, r"$X_n = x \in C$")
    box(c, 4.2, 3.0, 8.4, 3.8, r"$Y_n = 1$: $X_{n+1} \sim \nu$")
    box(c, 4.2, 1.0, 8.4, 1.8, r"$Y_n = 0$: $X_{n+1} \sim R(x, \cdot)$")
    box(c, 0, -0.4, 2.4, 0.4, r"$X_n = x \notin C$")
    box(c, 4.2, -0.4, 8.4, 0.4, r"$Y_n = 0$: $X_{n+1} \sim P(x, \cdot)$")
    c.arrow((2.4, 2.55), (4.2, 3.4))
    c.arrow((2.4, 2.25), (4.2, 1.4))
    c.arrow((2.4, 0), (4.2, 0))
    c.label((3.3, 3.05), r"\varepsilon", pos="above left", size="footnotesize")
    c.label((3.3, 1.75), r"1 - \varepsilon", pos="below left", size="footnotesize")
    c.label((3.3, 0), r"1", pos="above", size="footnotesize")
    c.label((6.3, -0.9), r"then toss $Y_{n+1}$ if $X_{n+1} \in C$", pos="center", math=False,
            size="footnotesize")
