"""G6, Chapter 3, fig:sdf-hyperelliptic-cycles. Four loops round pairs of consecutive fifth roots of unity.

The crosses are the roots zeta^k of x^5 - 1, zeta = e^{2 pi i/5}. The loop c_k, k = 1 to 4, is an ellipse with its
centre at the midpoint of zeta^{k-1} and zeta^k and its long axis along the chord, run counterclockwise. The program
checks that c_k contains exactly these two roots, that multiplication by zeta takes c_k to c_{k+1}, and that y = sqrt
(x^5 - 1) continued along c_1 comes back to its first value.
"""

import cmath
import math

import numpy as np

from mhb.figlib import FULL, figure

ZETA = cmath.exp(2j * math.pi / 5)
ROOTS = [ZETA ** k for k in range(5)]
LONG, SHORT = 0.86, 0.3


def loop(k, n=361):
    a, b = ZETA ** (k - 1), ZETA ** k
    m, d = (a + b) / 2, (b - a) / abs(b - a)
    return [m + d * complex(LONG * math.cos(t), SHORT * math.sin(t)) for t in np.linspace(0, 2 * math.pi, n)]


def winding(path, p):
    return round(sum(cmath.phase((path[j + 1] - p) / (path[j] - p)) for j in range(len(path) - 1)) / (2 * math.pi))


for k in range(1, 5):
    assert [winding(loop(k), r) for r in ROOTS] == [1 if j in (k - 1, k) else 0 for j in range(5)]
    if k < 4:
        assert all(abs(ZETA * p - q) < 1e-12 for p, q in zip(loop(k), loop(k + 1)))
y = y0 = cmath.sqrt(loop(1)[0] ** 5 - 1)
for x in loop(1, 4001):
    r = cmath.sqrt(x ** 5 - 1)
    y = r if abs(r - y) < abs(r + y) else -r
assert abs(y - y0) < 1e-9

ALT = ("The plane with five crosses at the corners of a regular pentagon, marked 1, zeta, zeta squared, zeta cubed "
       "and zeta to the fourth. Four long ovals c 1 to c 4 with arrows go counterclockwise round consecutive pairs "
       "of crosses. Neighbouring ovals overlap round the cross that they share.")


def xy(z):
    return (z.real, z.imag)


@figure("g6-sdf-hyperelliptic-cycles", size=(FULL * 0.7, 2.7), alt=ALT)
def plot(c):
    s = 0.05
    for k, z in enumerate(ROOTS):
        x, y = xy(z)
        c.segment((x - s, y - s), (x + s, y + s), color="ink", width=1.1)
        c.segment((x - s, y + s), (x + s, y - s), color="ink", width=1.1)
        name = ("1", r"\zeta", r"\zeta^2", r"\zeta^3", r"\zeta^4")[k]
        c.label(xy(z), name, pos=("left", "below", "right", "right", "above")[k], size="footnotesize", gap=5)
    for k in range(1, 5):
        p = loop(k)
        c.path([xy(z) for z in p], color="accent" if k % 2 else "ink", width=1.0, closed=True)
        j = 270                                     # the outer side of the ellipse
        c.arrow(xy(p[j]), xy(p[j + 4]), color="accent" if k % 2 else "ink", width=1.0)
        m = p[j]
        c.label(xy(m), f"c_{k}", pos=math.degrees(cmath.phase(m)), size="small")
    c.point((0, 0), "0", pos="below", r=1.4, size="footnotesize")
