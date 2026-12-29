"""A18, Chapter 1, fig:weya-basis. The basis of A_1(k) as a grid: the point (a, b) stands for x^a d^b (d for del).
One point (a, b) is marked, with the bracket [d, .] as an arrow to the left, to a x^(a-1) d^b, and the bracket
[., x] as an arrow down, to b x^a d^(b-1). Checked: the product of normal forms by the rule
x^a d^b . x^c d^e = sum_j j! C(b, j) C(c, j) x^(a+c-j) d^(b+e-j) acts on x^m (m <= 9) as the composition of the
operators, and with it [d, x^a d^b] = a x^(a-1) d^b and [x^a d^b, x] = b x^a d^(b-1) for all a, b <= 6."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

from math import comb, factorial  # noqa: E402


def mul(P, Q):
    """The product of two elements of A_1 in normal form, as dicts {(a, b): coefficient} for x^a d^b."""
    out = {}
    for (a, b), u in P.items():
        for (c, e), v in Q.items():
            for j in range(min(b, c) + 1):
                key = (a + c - j, b + e - j)
                out[key] = out.get(key, 0) + u * v * factorial(j) * comb(b, j) * comb(c, j)
    return {k: v for k, v in out.items() if v}


def bracket(P, Q):
    out = mul(P, Q)
    for k, v in mul(Q, P).items():
        out[k] = out.get(k, 0) - v
    return {k: v for k, v in out.items() if v}


def act(P, f):
    """P applied to a polynomial f of k[x], f a dict {exponent: coefficient}."""
    out = {}
    for (a, b), u in P.items():
        for m, v in f.items():
            if m >= b:
                out[m - b + a] = out.get(m - b + a, 0) + u * v * factorial(m) // factorial(m - b)
    return {k: v for k, v in out.items() if v}


D, X = {(0, 1): 1}, {(1, 0): 1}
assert bracket(D, X) == {(0, 0): 1}
monos = [{(a, b): 1} for a in range(4) for b in range(4)]
for P in monos:
    for Q in monos:
        for m in range(10):
            assert act(mul(P, Q), {m: 1}) == act(P, act(Q, {m: 1}))
for a in range(7):
    for b in range(7):
        M = {(a, b): 1}
        assert bracket(D, M) == ({(a - 1, b): a} if a else {})
        assert bracket(M, X) == ({(a, b - 1): b} if b else {})

A, B = 3, 2          # the marked point (a, b)
NA, NB = 5, 4        # the grid shows 0 <= a <= NA and 0 <= b <= NB

ALT = ("A grid of dots, with a axis to the right and b axis upward, the dot at (a, b) standing for x to the a del to "
       "the b. One dot is marked x to the a del to the b. An arrow labelled with the bracket of del and a dot goes "
       "from it one step to the left, to the dot marked a times x to the a minus 1 del to the b. An arrow labelled "
       "with the bracket of a dot and x goes one step down, to the dot marked b times x to the a del to the b minus 1.")


@figure("a18-weya-basis", size=(3.7, 2.5), aspect="equal", alt=ALT)
def draw(c):
    c.grid(0, NA, 0, NB, color="light")
    c.path([(-0.3, -0.45), (NA + 0.55, -0.45)], color="ink", width=style.AXIS, arrow="->")
    c.path([(-0.45, -0.3), (-0.45, NB + 0.55)], color="ink", width=style.AXIS, arrow="->")
    c.label((NA + 0.55, -0.45), "a", pos="right", gap=2)
    c.label((-0.45, NB + 0.55), "b", pos="above", gap=2)
    for x, t in ((0, "0"), (A - 1, "a-1"), (A, "a")):
        c.tick((x, -0.45), (0, 1))
        c.label((x, -0.45), t, pos="below", size="footnotesize", gap=2.6)
    for y, t in ((0, "0"), (B - 1, "b-1"), (B, "b")):
        c.tick((-0.45, y), (1, 0))
        c.label((-0.45, y), t, pos="left", size="footnotesize", gap=2.6)
    for a in range(NA + 1):
        for b in range(NB + 1):
            if (a, b) not in ((A, B), (A - 1, B), (A, B - 1)):
                c.point((a, b), r=1.3, color="muted")
    s = 0.16
    c.arrow((A - s, B), (A - 1 + s, B), color="accent", width=style.CURVE)
    c.arrow((A, B - s), (A, B - 1 + s), color="accent", width=style.CURVE)
    c.label((A - 0.5, B), r"[\partial, \cdot\,]", pos="above", gap=3, size="footnotesize")
    c.label((A, B - 0.5), r"[\,\cdot, x]", pos="right", gap=3, size="footnotesize")
    c.point((A, B), r"x^a\partial^b", pos="above right", r=2.0, halo=True)
    c.point((A - 1, B), r"a\,x^{a-1}\partial^b", pos="above left", r=2.0, halo=True)
    c.point((A, B - 1), r"b\,x^a\partial^{b-1}", pos="below right", r=2.0, halo=True)
