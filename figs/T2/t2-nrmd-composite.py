"""T2, Chapter 2, fig:nrmd-composite. The field Q(i, sqrt 5), its quadratic subfields and their discriminants.

The program computes the discriminants of the quadratic fields, and that of the products of the integral bases 1, i and
1, omega from the traces of products. It checks 400 = (-4)^2 5^2, and that 400 = (-4) * 5 * (-20).
"""

from fractions import Fraction as F
from math import gcd

from mhb.figlib import figure


def quad(d):
    return d if d % 4 == 1 else 4 * d


def mul(p, q):
    """Elements a + b i + c s + d i s with i^2 = -1, s^2 = 5."""
    out = [F(0)] * 4
    for j, x in enumerate(p):
        for k, y in enumerate(q):
            out[j ^ k] += x * y * (-1 if j & k & 1 else 1) * (5 if j & k & 2 else 1)
    return out


def det(m):
    return m[0][0] if len(m) == 1 else sum(
        (-1) ** j * m[0][j] * det([r[:j] + r[j + 1:] for r in m[1:]]) for j in range(len(m)))


H = F(1, 2)
ONE, I, W = [F(1), F(0), F(0), F(0)], [F(0), F(1), F(0), F(0)], [H, F(0), H, F(0)]
BASIS = [ONE, I, W, mul(I, W)]
D = det([[4 * mul(p, q)[0] for q in BASIS] for p in BASIS])
assert [quad(d) for d in (-1, 5, -5)] == [-4, 5, -20] and gcd(4, 5) == 1
assert D == 400 == (-4) ** 2 * 5 ** 2 == (-4) * 5 * (-20)

ALT = ("A diagram of fields. At the top Q(i, sqrt 5) with the discriminant 400. Three lines lead down to Q(i) with -4, "
       "Q(sqrt 5) with 5 and Q(sqrt -5) with -20, and three lines lead from these to Q with 1. The lines through Q(i) "
       "and Q(sqrt 5) are thick.")

NODES = {"top": ((0, 2), r"\mathbb{Q}(i, \sqrt 5)", "400"), "a": ((-2, 1), r"\mathbb{Q}(i)", "-4"),
         "b": ((0, 1), r"\mathbb{Q}(\sqrt 5)", "5"), "c": ((2, 1), r"\mathbb{Q}(\sqrt{-5})", "-20"),
         "q": ((0, 0), r"\mathbb{Q}", "1")}


@figure("t2-nrmd-composite", size=(3.3, 2.5), aspect="auto", alt=ALT)
def plot(c):
    c.view(-2.8, 2.8, -0.35, 2.35)
    for k in "abc":
        x = NODES[k][0][0]
        col, w = ("muted", 0.6) if k == "c" else ("accent", 1.2)
        c.segment((x * 0.16, 1.76), (x * 0.84, 1.24), color=col, width=w)
        c.segment((x * 0.84, 0.76), (x * 0.16, 0.24), color=col, width=w)
    for (x, y), name, d in NODES.values():
        c.label((x, y + 0.09), name, pos="center")
        c.label((x, y - 0.11), d, pos="center", size="footnotesize", color="accent")
