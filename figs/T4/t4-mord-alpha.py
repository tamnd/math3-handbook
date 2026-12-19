"""T4, Chapter 4, fig:mord-alpha.

The map alpha on E : y^2 = x^3 - x, as a diagram. On the left, the four rational points O, T = (0, 0), (1, 0) and
(-1, 0); on the right, the six square classes 1, -1, 2, -2, 3, -3. The classes 1 and -1, the candidates (the
divisors of b = -1), are in ink, and the other four are grey. Four arrows show alpha(O) = 1, alpha(T) = b = -1,
alpha(1, 0) = 1 and alpha(-1, 0) = -1.

The method: the program computes alpha by its definition (1 at O, b at T, the class of x otherwise), reduces each
value to its squarefree part, and checks that the image is the set of candidates {1, -1}.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

B = -1


def squarefree(n):
    s, m, p = (-1 if n < 0 else 1), abs(n), 2
    while p * p <= m:
        while m % (p * p) == 0:
            m //= p * p
        p += 1
    return s * m


def cls(x):
    x = Fr(x)
    return squarefree(x.numerator * x.denominator)


PTS = [("O", None), ("T = (0, 0)", "T"), ("(1, 0)", (1, 0)), ("(-1, 0)", (-1, 0))]


def alpha(p):
    if p is None:
        return 1
    if p == "T":
        return cls(B)
    return cls(p[0])


IMG = {name: alpha(p) for name, p in PTS}
for name, p in PTS:
    if isinstance(p, tuple):
        assert p[1] ** 2 == p[0] ** 3 - p[0]
CANDIDATES = {s * d for d in range(1, abs(B) + 1) if B % d == 0 for s in (1, -1)}
assert set(IMG.values()) == CANDIDATES == {1, -1}
CLASSES = [1, -1, 2, -2, 3, -3]

ALT = ("A diagram with two columns. The left column lists the points O, T = (0, 0), (1, 0) and (-1, 0) of the curve. "
       "The right column lists the square classes 1, -1, 2, -2, 3 and -3; the first two are in black and the other "
       "four in grey. Arrows go from O and from (1, 0) to the class 1, and from T and from (-1, 0) to the class -1. "
       "No arrow reaches 2, -2, 3 or -3.")


@figure("t4-mord-alpha", size=(FULL, 2.0), aspect="auto", alt=ALT)
def alpha_map(c):
    c.view(-0.6, 10.6, -0.6, 6.3)
    c.text((1.0, 5.9), "Points of the curve", pos="center", size="footnotesize")
    c.text((8.8, 5.9), "Square classes", pos="center", size="footnotesize")
    ly = {name: 4.8 - 1.4 * i for i, (name, _) in enumerate(PTS)}
    ry = {d: 5.0 - 0.95 * i for i, d in enumerate(CLASSES)}
    for name, _ in PTS:
        c.label((1.0, ly[name]), name, pos="center")
    for d in CLASSES:
        c.label((8.8, ry[d]), str(d), pos="center", color="ink" if d in CANDIDATES else "muted")
    for name, _ in PTS:
        c.arrow((2.4, ly[name]), (8.2, ry[IMG[name]]), width=0.6)
    c.label((5.3, 5.6), r"\alpha", pos="center")
