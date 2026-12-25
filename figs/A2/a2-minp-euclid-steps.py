"""A2, Chapter 5, fig:minp-euclid-steps. The degrees of the remainders in Euclid's algorithm.

For a = x^6 + 1 and b = x^5 + 2x^3 + x + 1 over Q the remainders r_0 = a, r_1 = b, r_2, ... have degrees 6, 5, 4, 3,
2, 1, 0, and the next remainder is 0, so the gcd is 1. For x^3 - 1 and x^2 - 1 the degrees are 3, 2, 1 and then the
remainder is 0, so the gcd is the monic x - 1. The method: the program runs the algorithm with fractions.
"""

from fractions import Fraction as Fr

from mhb.figlib import WIDE, figure, style


def trim(p):
    while p and p[-1] == 0:
        p = p[:-1]
    return p


def mod(a, b):
    a = trim(list(a))
    while len(a) >= len(b):
        q = a[-1] / b[-1]
        s = len(a) - len(b)
        a = trim([a[i] - (q * b[i - s] if i >= s else 0) for i in range(len(a))])
    return a


def remainders(a, b):
    rs = [a, b]
    while rs[-1]:
        rs.append(mod(rs[-2], rs[-1]))
    return rs


R1 = remainders([Fr(x) for x in (1, 0, 0, 0, 0, 0, 1)], [Fr(x) for x in (1, 1, 0, 2, 0, 1)])
R2 = remainders([Fr(x) for x in (-1, 0, 0, 1)], [Fr(x) for x in (-1, 0, 1)])
D1 = [len(r) - 1 for r in R1[:-1]]
D2 = [len(r) - 1 for r in R2[:-1]]
assert D1 == [6, 5, 4, 3, 2, 1, 0] and not R1[-1]           # gcd 1
assert D2 == [3, 2, 1] and not R2[-1]
assert [x / R2[-2][-1] for x in R2[-2]] == [-1, 1]          # gcd x - 1

ALT = ("Axes with the step k across and the degree of the remainder r_k up. A legend at the top right names the two "
       "pairs. A first line falls from 6 to 0 in six steps, and at step 7 a hollow mark at the bottom stands for the "
       "zero remainder. A second, dashed line falls from 3 to 1 in two steps and reaches the zero remainder at step "
       "3.")


@figure("a2-minp-euclid-steps", size=(WIDE, 2.4), alt=ALT)
def euclid_steps(c):
    z = -1.2
    c.axes(0, 7.5, z, 6.3, xlabel="k", ylabel="\\deg r_k", xticks=range(8), yticks=range(7),
           origin=(0, z), zero="")
    c.segment((0, z + 0.6), (7.5, z + 0.6), color="light", width=style.GRID)
    for ds, col, dash, k0, name in ((D1, "series1", "solid", 7, "x^6 + 1,\\ x^5 + 2x^3 + x + 1"),
                                    (D2, "series2", "dashed", 3, "x^3 - 1,\\ x^2 - 1")):
        pts = [(k, d) for k, d in enumerate(ds)]
        c.path(pts + [(k0, z + 0.6)], color=col, width=style.CURVE, dash=dash)
        for p in pts:
            c.point(p, color=col)
        c.point((k0, z + 0.6), color=col, hollow=True)
        y = 6.2 if col == "series1" else 5.4
        c.segment((3.2, y), (3.9, y), color=col, width=style.CURVE, dash=dash)
        c.label((3.9, y), name, pos="right", color=col)
    c.text((7.5, z + 0.6), "remainder 0", pos="right", color="muted")
