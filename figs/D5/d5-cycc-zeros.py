"""D5, Chapter 6, fig:cycc-zeros. The defining sets of the Hamming code of length 15 and of the cyclic Golay code.

The residue i stands for the root alpha^i of x^n - 1. The program finds the coset of 1 for the multiplication by 2, and
checks in the field that alpha^i is a root of the generator polynomial exactly for these i.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure


def coset(n):
    k = [1]
    while 2 * k[-1] % n != 1:
        k.append(2 * k[-1] % n)
    return k


def rem(a, g):
    while a.bit_length() >= g.bit_length():
        a ^= g << (a.bit_length() - g.bit_length())
    return a


def zeros(n, exps):
    g = sum(1 << e for e in exps)
    out = set()
    for i in range(n):
        # The value g(alpha^i) in F_2[x]/(g), with alpha the class of x.
        v = 0
        for e in exps:
            v ^= rem(1 << (e * i % n), g)
        if v == 0:
            out.add(i)
    return out


K15, K23 = coset(15), coset(23)
assert zeros(15, (0, 1, 4)) == set(K15) == {1, 2, 4, 8}
assert zeros(23, (0, 2, 4, 5, 6, 10, 11)) == set(K23) == {1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18}

ALT = ("Two circles of residues, clockwise from 0 at the top. On the left, with 15 residues, the points 1, 2, 4 and 8 are "
       "filled and joined by a closed path. On the right, with 23 residues, the points 1, 2, 3, 4, 6, 8, 9, 12, 13, 16 "
       "and 18 are filled and joined by a closed path in the order 1, 2, 4, 8, 16, 9, 18, 13, 3, 6, 12.")


@figure("d5-cycc-zeros", size=(FULL, 2.75), alt=ALT)
def draw(c):
    for n, k, cx in ((15, K15, 0.0), (23, K23, 3.0)):
        def at(i, r=1.0):
            t = pi / 2 - 2 * pi * i / n
            return cx + r * cos(t), r * sin(t)

        c.circle((cx, 0), 1, color="light", width=0.5)
        c.polygon([at(i) for i in k], color="accent", width=0.9)
        for i in range(n):
            on = i in k
            c.point(at(i), color="accent" if on else "ink", r=2.6, hollow=not on)
            c.label(at(i, 1.15), str(i), pos="center", size="scriptsize", gap=0)
