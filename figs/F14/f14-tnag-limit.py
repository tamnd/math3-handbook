"""F14, Chapter 11, fig:tnag-limit. The points of mu_1, mu_2, mu_4 and mu_8 over C with the squaring maps.

The program checks that squaring sends the points of each group onto those of the group before, two to one, and that the
marked points form a compatible sequence.
"""

from collections import Counter

import numpy as np

from mhb.figlib import FULL, figure, style

# the point e(k / 2^n) of mu_(2^n) is the number k; squaring keeps k / 2^n modulo 1 times 2, so k goes to k mod 2^(n-1)
MARK = (0, 1, 1, 1)
point = lambda n, k: np.exp(2j * np.pi * k / 2 ** n)
for n in range(1, 4):
    image = Counter(k % 2 ** (n - 1) for k in range(2 ** n))
    assert all(abs(point(n, k) ** 2 - point(n - 1, k % 2 ** (n - 1))) < 1e-12 for k in range(2 ** n))
    assert set(image.values()) == {2} and len(image) == 2 ** (n - 1)
    assert MARK[n] % 2 ** (n - 1) == MARK[n - 1]

ALT = ("Four circles in a row with the points of mu_1, mu_2, mu_4 and mu_8: 1, 2, 4 and 8 points at equal distances. Arrows "
       "with the name t to t squared go from each circle to the one on its left, and dots stand on the right for the next "
       "circles. One point on each circle is marked: 1, then -1, then i, then the root of unity zeta with the angle of 45 "
       "degrees.")


@figure("f14-tnag-limit", size=(FULL, 1.75), alt=ALT)
def limit(a):
    names = (("1", "right"), ("-1", "left"), ("i", "above"), (r"\zeta", "above right"))
    step = 3.9
    for n in range(4):
        x = step * n
        a.circle((x, 0), 1.0, color="light", width=style.AXIS)
        for k in range(2 ** n):
            z = point(n, k)
            marked = k == MARK[n]
            a.point((x + z.real, z.imag), color="accent" if marked else "ink", r=2.6 if marked else 1.7)
            if marked:
                a.label((x + z.real, z.imag), names[n][0], pos=names[n][1], size="small", color="accent")
        a.label((x, -1.55), rf"\mu_{{{2 ** n}}}", pos="center", size="small")
        a.path([(x + step - 1.15, -1.55), (x + 0.75, -1.55)], color="ink", width=style.VECTOR, arrow="->")
        a.label((x + step / 2 - 0.2, -1.55), r"t \mapsto t^2", pos="above", size="footnotesize")
    a.label((4 * step - 0.6, -1.55), r"\cdots", pos="center", size="small")
