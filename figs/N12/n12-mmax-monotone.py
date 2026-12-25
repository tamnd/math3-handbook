"""N12, Chapter 9, fig:mmax-monotone. Larger rectangles have smaller Dirichlet eigenvalues.

The Dirichlet eigenvalues of (0, a) x (0, 1) are pi^2 (j^2/a^2 + k^2) with j, k >= 1. (a) The rectangles for
a = 1, 1.5, 2, 3, each inside the next. (b) mu_1, mu_2, mu_3 divided by pi^2 against a in [1, 3], from the sorted
list of the modes with j, k <= 8. The program checks that the three curves decrease, that mu_2 = mu_3 at a = 1,
that mu_2 comes from (2, 1) for a >= 1, and that mu_3 comes from (1, 2) before sqrt(8/3) and from (3, 1) after.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def mus(a, n=3):
    vals = sorted(j * j / (a * a) + k * k for j in range(1, 9) for k in range(1, 9))
    return vals[:n]


A = np.linspace(1, 3, 401)
MU = np.array([mus(a) for a in A])
assert np.all(np.diff(MU, axis=0) <= 1e-12)
assert abs(MU[0, 1] - MU[0, 2]) < 1e-12 and abs(MU[0, 1] - 5) < 1e-12
assert np.allclose(MU[:, 0], 1 / A ** 2 + 1) and np.allclose(MU[:, 1], 4 / A ** 2 + 1)
AC = math.sqrt(8 / 3)
for a, m in zip(A, MU[:, 2]):
    want = 1 / a ** 2 + 4 if a <= AC else 9 / a ** 2 + 1
    assert abs(m - want) < 1e-12
assert abs((1 / AC ** 2 + 4) - (9 / AC ** 2 + 1)) < 1e-12

ALT = ("Two panels. Left: four rectangles of height 1 with a common corner at the origin and widths 1, 1.5, 2 "
       "and 3, each inside the next. Right: three decreasing curves against a from 1 to 3: mu_1/pi^2 from 2 to "
       "1.11, mu_2/pi^2 from 5 to 1.44, and mu_3/pi^2 from 5 to 2, which starts at the same point as mu_2 and "
       "has a corner at a = 1.63.")

COLS = ["series1", "series2", "series3"]


@figure("n12-mmax-monotone", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def monotone(a, b):
    a.axes(0, 3.2, 0, 1.3, xlabel="", ylabel="", xticks=[1, 1.5, 2, 3], yticks=[1], over=0.15)
    for w, col in zip((3, 2, 1.5, 1), ("light", "muted", "series2", "series1")):
        a.polygon([(0, 0), (w, 0), (w, 1), (0, 1)], color=col, width=0.8)
    b.axes(1, 3, 0, 5.5, xlabel="a", ylabel="", xticks=[1, 2, 3], yticks=[1, 2, 3, 4, 5], origin=(1, 0),
           over=0.15)
    for i in range(3):
        b.curve(list(zip(A.tolist(), MU[:, i].tolist())), color=COLS[i], width=0.9)
        b.label((3, MU[-1, i]), f"\\mu_{i + 1}/\\pi^2", pos=("below right", "above right", "above right")[i],
                size="scriptsize", color=COLS[i])
    b.point((AC, 9 / AC ** 2 + 1), color="series3", r=1.4)
    b.segment((AC, 0), (AC, 9 / AC ** 2 + 1), color="muted", width=0.4, dash="dashed")
    b.label((AC, 0), "\\sqrt{8/3}", pos="above right", size="scriptsize", color="muted")
    a.caption = r"$(0, a) \times (0, 1)$, $a = 1, 1.5, 2, 3$"
    b.caption = r"$\mu_1, \mu_2, \mu_3$ divided by $\pi^2$"
