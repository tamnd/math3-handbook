"""N8, Chapter 9, fig:fagr-opening. The eight characters of Z/8Z as points on the unit circle.

The character chi_k takes the value e^(2 pi i jk/8) at the class of j. Each panel has the eight eighth roots of unity
as hollow dots, the values of one character as full dots, the classes j that have each value as labels, and segments
from the value at j to the value at j + 1. The program checks chi_k(j + l) = chi_k(j) chi_k(l) for all j, k and l, that
the number of values of chi_k is 8 / gcd(8, k), and that the eight values add up to 0 unless k = 0.
"""

import cmath
import math

from mhb.figlib import FULL, figure

N = 8


def chi(k, j):
    return cmath.exp(2j * math.pi * ((j * k) % N) / N)


for k in range(N):
    for j in range(N):
        for m in range(N):
            assert abs(chi(k, (j + m) % N) - chi(k, j) * chi(k, m)) < 1e-12
    assert len({(j * k) % N for j in range(N)}) == N // math.gcd(N, k)
    assert abs(sum(chi(k, j) for j in range(N)) - (N if k == 0 else 0)) < 1e-12

ALT = ("Eight small circles for k from 0 to 7, each with the eight eighth roots of unity marked. For k = 0 all "
       "classes sit at the point 1. For k = 1 the classes 0 to 7 go round once and join to a regular octagon. For k = 2 "
       "they go round twice on a square, for k = 3 they join to an eight-pointed star, and for k = 4 they alternate "
       "between 1 and -1. For k = 5, 6 and 7 the pictures are those of k = 3, 2 and 1 in the other direction.")


@figure("n8-fagr-opening", size=(FULL, 2.9), panels=8, cols=4, alt=ALT)
def opening(*cs):
    for k, c in enumerate(cs):
        c.circle((0, 0), 1, color="light", width=0.6)
        pts = [(chi(k, j).real, chi(k, j).imag) for j in range(N)]
        for j in range(N):
            c.segment(pts[j], pts[(j + 1) % N], color="series1", width=0.8)
        for r in range(N):
            z = chi(1, r)
            here = [j for j in range(N) if (j * k) % N == r]
            c.point((z.real, z.imag), color="series1" if here else "muted", hollow=not here, r=1.7 if here else 1.1)
            text = ",".join(map(str, here)) if k else (r"\text{all } j" if here else "")
            if text and k == 4:
                c.label((z.real, z.imag), text, pos="above right" if r == 0 else "above left", size="tiny", gap=2)
            elif text:
                c.label((1.28 * z.real, 1.28 * z.imag), text, pos="center", size="tiny")
        c.label((0, -1.62), f"k = {k}", pos="center", size="scriptsize")
