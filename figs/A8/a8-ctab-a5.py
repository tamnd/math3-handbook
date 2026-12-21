"""A8, Chapter 4, fig:ctab-a5. The character table of A_5 with the golden values.

The program works in Q(sqrt 5), with a + b sqrt 5 stored as a pair of fractions. It takes the classes of A_5 in the
order 1, (1 2)(3 4), (1 2 3), (1 2 3 4 5), (1 3 5 2 4) with sizes 1, 15, 20, 12, 12, and the five rows of the table.
It checks the row and the column orthogonality relations exactly, that phi = (1 + sqrt 5)/2 satisfies
phi^2 = phi + 1, and that swapping the two columns of 5-cycles swaps the two rows of degree 3 and fixes the others.
It also checks on the 60 even permutations that the 5-cycles form two classes of 12 which conjugation by (1 2)
exchanges.
"""

import itertools
from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint


class Q5:
    def __init__(self, a, b=0):
        self.a, self.b = F(a), F(b)

    def __add__(self, o):
        return Q5(self.a + o.a, self.b + o.b)

    def __mul__(self, o):
        return Q5(self.a * o.a + 5 * self.b * o.b, self.a * o.b + self.b * o.a)

    def __eq__(self, o):
        return self.a == o.a and self.b == o.b


PHI, PHI2 = Q5(F(1, 2), F(1, 2)), Q5(F(1, 2), F(-1, 2))
assert PHI * PHI == PHI + Q5(1)
SIZES = [1, 15, 20, 12, 12]
I = Q5
TABLE = [[I(1), I(1), I(1), I(1), I(1)], [I(3), I(-1), I(0), PHI, PHI2], [I(3), I(-1), I(0), PHI2, PHI],
         [I(4), I(0), I(1), I(-1), I(-1)], [I(5), I(1), I(-1), I(0), I(0)]]
for x in TABLE:
    for y in TABLE:
        s = Q5(0)
        for n, u, v in zip(SIZES, x, y):
            s = s + Q5(n) * u * v
        assert s == Q5(60 if x is y else 0)
for j in range(5):
    for k in range(5):
        s = Q5(0)
        for r in TABLE:
            s = s + r[j] * r[k]
        assert s == Q5(F(60, SIZES[j]) if j == k else 0)
SWAP = [0, 1, 2, 4, 3]
assert [[r[k] for k in SWAP] for r in TABLE] == [TABLE[i] for i in (0, 2, 1, 3, 4)]


def mul(p, q):
    return tuple(p[q[i]] for i in range(5))


def sign(p):
    return (-1) ** sum(1 for i, j in itertools.combinations(range(5), 2) if p[i] > p[j])


A5 = [p for p in itertools.permutations(range(5)) if sign(p) == 1]


def inv(p):
    out = [0] * 5
    for i, x in enumerate(p):
        out[x] = i
    return tuple(out)


C5 = (1, 2, 3, 4, 0)
K5 = {mul(mul(h, C5), inv(h)) for h in A5}
FIVES = [p for p in A5 if all(p[i] != i for i in range(5)) and mul(mul(mul(mul(p, p), p), p), p) == tuple(range(5))]
assert len(K5) == 12 and len(FIVES) == 24
T12 = (1, 0, 2, 3, 4)
assert {mul(mul(T12, g), T12) for g in K5} == set(FIVES) - K5

ALT = ("The character table of A 5 with columns 1, (1 2)(3 4), (1 2 3), (1 2 3 4 5), (1 3 5 2 4) of sizes 1, 15, 20, "
       "12, 12, and rows 1, 1, 1, 1, 1; 3, minus 1, 0, phi, 1 minus phi; 3, minus 1, 0, 1 minus phi, phi; 4, 0, 1, "
       "minus 1, minus 1; 5, 1, minus 1, 0, 0. The four cells with phi or 1 minus phi are shaded. A double arrow "
       "above the last two columns is marked conjugation by (1 2), and a double arrow at the left joins the two rows "
       "of degree 3.")

HEAD = ["1", r"(1\,2)(3\,4)", r"(1\,2\,3)", r"(1\,2\,3\,4\,5)", r"(1\,3\,5\,2\,4)"]
NAMES = [r"1", r"\chi_3", r"\chi_3'", r"\chi_4", r"\chi_5"]


def tex(v):
    if v == PHI:
        return r"\varphi"
    if v == PHI2:
        return r"1-\varphi"
    assert v.b == 0 and v.a.denominator == 1
    return str(v.a.numerator)


@figure("a8-ctab-a5", size=(FULL, 2.6), alt=ALT)
def a5(c):
    x0, cw, rh, top = 0.0, 1.85, 0.46, 1.5
    xs = [x0 + 1.1 + cw * (j + 0.5) for j in range(5)]
    for x, h, s in zip(xs, HEAD, SIZES):
        c.label((x, top), h, pos="center", size="footnotesize")
        c.label((x, top - 0.38), str(s), pos="center", size="scriptsize", color="muted")
    line = top - 0.62
    c.segment((x0 + 0.2, line), (xs[-1] + cw / 2, line), color="muted", width=0.4)
    c.segment((x0 + 1.1, top + 0.25), (x0 + 1.1, line - rh * 5), color="muted", width=0.4)
    for i, (name, row) in enumerate(zip(NAMES, TABLE)):
        y = line - rh * (i + 0.5)
        c.label((x0 + 0.65, y), name, pos="center", size="footnotesize")
        for x, v in zip(xs, row):
            t = tex(v)
            if "varphi" in t:
                c.region([(x - cw / 2 + 0.08, y - rh / 2 + 0.04), (x + cw / 2 - 0.08, y - rh / 2 + 0.04),
                          (x + cw / 2 - 0.08, y + rh / 2 - 0.04), (x - cw / 2 + 0.08, y + rh / 2 - 0.04)],
                         color="accent", k=0.82)
            c.label((x, y), t, pos="center", size="footnotesize")
    c.arrow((xs[3] + 0.2, top + 0.4), (xs[4] - 0.2, top + 0.4), color="accent", width=0.6, both=True)
    c.text(((xs[3] + xs[4]) / 2, top + 0.7), "conjugation by " + r"$(1\,2)$", pos="center", size="scriptsize",
           color="accent")
    y1, y2 = line - rh * 1.5, line - rh * 2.5
    c.arrow((x0 + 0.1, y1), (x0 + 0.1, y2), color="accent", width=0.6, both=True)
