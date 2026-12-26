"""C9, Chapter 4, fig:hmsg-rho. The rho of a hash of 12 bits.

The map f sends x to the first 12 bits of SHA-256 of the three lower case hexadecimal digits of x. The program
follows x_0 = 000, x_1 = f(x_0), ... and asserts that the first repeated value is x_34 = 497 = x_41, so that the tail
has 34 points and the cycle 7, and that x_33 = b56 and x_40 = 5b1 are different with the same value 497. It also
asserts that Floyd's method meets at i = 35, the least multiple of 7 that is at least 34.
"""

import hashlib
from math import cos, pi, sin

from mhb.figlib import figure, style


def f(x):
    return int.from_bytes(hashlib.sha256(format(x, "03x").encode()).digest(), "big") >> 244


X = [0]
while X.count(X[-1]) < 2:
    X.append(f(X[-1]))
T = X.index(X[-1])
C = len(X) - 1 - T
assert (T, C) == (34, 7) and X[33] != X[40] and f(X[33]) == f(X[40]) == X[34] == 0x497
assert (X[33], X[40]) == (0xB56, 0x5B1)
Y = [0]
for _ in range(100):
    Y.append(f(Y[-1]))
i = next(i for i in range(1, 50) if Y[i] == Y[2 * i])
assert i == 35

ALT = ("A shape like the Greek letter rho lying on its side. A row of 34 dots runs from x_0 = 000 on the left to "
       "x_33 = b56, and enters a circle of 7 dots at x_34 = 497. The circle goes round through x_40 = 5b1, which "
       "points back to x_34. So x_33 on the tail and x_40 on the circle both go to x_34: they are a collision.")

D, R = 0.26, 1.2
CX = D * T + R


def place(j):
    if j < T:
        return (D * j, 0.0)
    a = pi - 2 * pi * (j - T) / C
    return (CX + R * cos(a), R * sin(a))


@figure("c9-hmsg-rho", size=(5.0, 2.1), aspect="equal", alt=ALT)
def rho(c):
    pts = [place(j) for j in range(T + C)]
    c.path(pts[:T + 1], color="muted", width=style.CONSTR)
    c.path(pts[T:] + [pts[T]], color="muted", width=style.CONSTR)
    for j in (5, 20):
        c.arrow(pts[j], pts[j + 1], color="ink", width=style.VECTOR)
    c.arrow(pts[T + C - 1], pts[T], color="accent", width=style.VECTOR)
    c.arrow(pts[T - 1], pts[T], color="accent", width=style.VECTOR)
    c.scatter(pts, color="ink", r=1.3)
    c.point(pts[0], r"x_0 = \mathtt{000}", pos="below", color="ink", size="footnotesize")
    c.point(pts[T - 1], r"x_{33} = \mathtt{b56}", pos="below left", color="accent", size="footnotesize")
    c.point(pts[T], r"x_{34} = \mathtt{497}", pos="above left", color="accent", size="footnotesize")
    c.point(pts[T + C - 1], r"x_{40} = \mathtt{5b1}", pos="below", color="accent", size="footnotesize")
