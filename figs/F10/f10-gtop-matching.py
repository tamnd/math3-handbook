"""F10, Chapter 2, fig:gtop-matching. A matching family of continuous functions on three open intervals, and its
amalgamation.

The intervals are U_1 = (0, 1.8), U_2 = (1.2, 3) and U_3 = (2.4, 4), which cover U = (0, 4). The section s_1 is the
polynomial 0.2 + 0.6 x - 0.15 x^2 on U_1; s_2 and s_3 are written with other formulas. The program checks that the three
agree on the overlaps (1.2, 1.8) and (2.4, 3), so they match, and that the function s, which is s_i on U_i, is well
defined on U. The overlaps are shaded.
"""

import numpy as np

from mhb.figlib import FULL, figure

from _gtop import bar, covers, meet

U = (0.0, 4.0)
COVER = [(0.0, 1.8), (1.2, 3.0), (2.4, 4.0)]
assert covers(COVER, U)


def s1(x):
    return 0.2 + 0.6 * x - 0.15 * x ** 2


def s2(x):  # the same polynomial, expanded about 2
    return 0.8 - 0.15 * (x - 2) ** 2


def s3(x):  # the same again, expanded about 3
    return 0.65 - 0.3 * (x - 3) - 0.15 * (x - 3) ** 2


PIECES = [s1, s2, s3]
for i in range(3):
    for j in range(3):
        o = meet(COVER[i], COVER[j])
        if o:
            xs = np.linspace(o[0], o[1], 101)
            assert np.max(np.abs(PIECES[i](xs) - PIECES[j](xs))) < 1e-12


def s(x):
    for (a, b), f in zip(COVER, PIECES):
        if a < x < b:
            return f(x)
    raise ValueError(x)


XS = np.linspace(0.01, 3.99, 300)
assert max(abs(s(x) - s1(x)) for x in XS) < 1e-12
assert 0.2 < min(s(x) for x in XS) and max(s(x) for x in XS) <= 0.8 + 1e-12

ALT = ("Four small panels with the same axes. In the first three a curve is drawn over one of the intervals U 1, U 2, "
       "U 3, shown as a bar under the curve; the overlaps with the other intervals are shaded. The fourth panel shows "
       "one curve over the whole interval U, the function glued from the three.")

LO, HI = -0.3, 0.95


def frame(c, shade):
    for a, b in shade:
        c.region([(a, LO + 0.2), (b, LO + 0.2), (b, HI), (a, HI)], color="muted", k=0.88)
    c.view(-0.2, 4.2, LO - 0.05, HI + 0.05)


@figure("f10-gtop-matching", size=(FULL, 1.3), panels=4, alt=ALT)
def matching(*cs):
    for i, c in enumerate(cs[:3]):
        a, b = COVER[i]
        frame(c, [o for j in range(3) if j != i and (o := meet(COVER[i], COVER[j]))])
        xs = np.linspace(a, b, 120)
        c.curve(np.stack([xs, PIECES[i](xs)], axis=1))
        bar(c, a, b, LO + 0.05, "", color="ink")
        c.caption = f"$s_{i + 1}$ on $U_{i + 1}$"
    c = cs[3]
    frame(c, [])
    c.curve(np.stack([XS, [s(x) for x in XS]], axis=1))
    bar(c, *U, LO + 0.05, "", color="ink")
    c.caption = "$s$ on $U$"
