"""F14, Chapter 11, fig:tnag-functor. The group SL_2 at three algebras over F_2, with the maps between the groups.

The program lists all matrices of determinant 1 over F_2, F_4 and F_2[e] with e^2 = 0, and checks the numbers 6, 60 and
48, the images of the inclusions, and the size 8 of each fibre of the map e -> 0.
"""

from collections import Counter
from itertools import product

from mhb.figlib import FULL, figure, style


def multiply(square):
    """The product on pairs (a, b) = a + b s over F_2, where s^2 = square[0] + square[1] s."""
    def mul(x, y):
        c = x[1] & y[1]
        return ((x[0] & y[0]) ^ (c & square[0]), (x[0] & y[1]) ^ (x[1] & y[0]) ^ (c & square[1]))
    return mul


def sl2(mul):
    pairs = list(product((0, 1), repeat=2))
    out = []
    for m in product(pairs, repeat=4):
        p, q = mul(m[0], m[3]), mul(m[1], m[2])
        if (p[0] ^ q[0], p[1] ^ q[1]) == (1, 0):
            out.append(m)
    return out


FOUR, DUAL = sl2(multiply((1, 1))), sl2(multiply((0, 0)))
constant = lambda group: [m for m in group if all(x[1] == 0 for x in m)]
assert (len(constant(FOUR)), len(FOUR), len(DUAL)) == (6, 60, 48) and constant(FOUR) == constant(DUAL)
FIBRES = Counter(tuple(x[0] for x in m) for m in DUAL)
assert len(FIBRES) == 6 and set(FIBRES.values()) == {8}

ALT = ("Above: a row of three algebras. An arrow goes from F_2 in the middle to F_4 on the left, and two arrows go between "
       "F_2 and F_2[e] on the right, one in each direction. Below each algebra stands its group SL_2, drawn with one dot for "
       "each element: 60 dots for F_4, 6 dots for F_2, and 48 dots in 6 columns of 8 for F_2[e]. The same arrows go between "
       "the groups. In the groups of F_4 and F_2[e] the 6 dots of the image of SL_2(F_2) are marked.")
X = (0.0, 5.0, 10.0)
S = 0.3


@figure("f14-tnag-functor", size=(FULL, 2.75), alt=ALT)
def functor(a):
    names = (r"\mathbb{F}_4", r"\mathbb{F}_2", r"\mathbb{F}_2[e]")
    for x, n, count in zip(X, names, (60, 6, 48)):
        a.label((x, 4.6), n, pos="center", size="small")
        a.label((x, 3.35), rf"\operatorname{{SL}}_2({n})", pos="center", size="small")
        a.text((x, -0.55), f"{count} elements", size="footnotesize", color="muted")
    for y, gap in ((4.6, 0.75), (3.35, 1.1)):
        a.path([(X[1] - gap + 0.15, y), (X[0] + gap, y)], color="ink", width=style.VECTOR, arrow="->")
        a.path([(X[1] + gap - 0.15, y + 0.1), (X[2] - gap, y + 0.1)], color="ink", width=style.VECTOR, arrow="->")
        a.path([(X[2] - gap, y - 0.1), (X[1] + gap - 0.15, y - 0.1)], color="ink", width=style.VECTOR, arrow="->")
        a.label(((X[1] + X[2]) / 2, y - 0.1), "e = 0", pos="below", size="footnotesize", color="muted")
    a.path([(-1.6, 3.95), (11.6, 3.95)], color="light", width=style.CONSTR)
    for k in range(60):
        x, y = X[0] + (k % 10 - 4.5) * S, (k // 10) * S * 1.2
        a.point((x, y), color="accent" if k < 6 else "muted", r=1.9 if k < 6 else 1.3)
    for k in range(6):
        a.point((X[1] + (k - 2.5) * S, 0), color="accent", r=1.9)
        for j in range(8):
            a.point((X[2] + (k - 2.5) * S, j * S), color="muted" if j else "accent", r=1.3 if j else 1.9)
