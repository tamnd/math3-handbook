"""G14, Chapter 5, fig:sdua-quartic. The numbers h^0 and h^1 of O_C(m) for a plane curve C of degree 4.

The program computes both rows from the numbers of the plane and checks that a half turn exchanges them.
"""

from math import comb

from mhb.figlib import FULL, figure

D, LOW, HIGH = 4, -3, 4


def form(m):
    """The dimension of the space of forms of degree m in three variables."""
    return comb(m + 2, 2) if m >= 0 else 0


H0 = {m: form(m) - form(m - D) for m in range(LOW, HIGH + 1)}
CHI = {m: (m + 2) * (m + 1) // 2 - (m - D + 2) * (m - D + 1) // 2 for m in H0}
H1 = {m: H0[m] - CHI[m] for m in H0}
assert [H0[m] for m in H0] == [0, 0, 0, 1, 3, 6, 10, 14]
assert all(H1[m] == H0[1 - m] for m in H0)

ALT = ("Two rows of numbers for m from -3 to 4. The upper row is 0, 0, 0, 1, 3, 6, 10, 14, and the lower row is 14, "
       "10, 6, 3, 1, 0, 0, 0. Five thin lines go through one marked point in the centre. They join 14 to 14, 10 to "
       "10, 6 to 6, 3 to 3 and 1 to 1.")


@figure("g14-sdua-quartic", size=(FULL, 1.9), alt=ALT)
def quartic(c):
    u, y = 1.35, 1.1
    for m in H0:
        c.label((u * m, 1.9), str(m), pos="center", size="footnotesize", color="muted")
        c.label((u * m, y), str(H0[m]), pos="center", size="small", color="series1")
        c.label((u * m, -y), str(H1[m]), pos="center", size="small", color="series2")
        if H0[m] > 0:
            c.segment((u * m, y - 0.3), (u * (1 - m), 0.3 - y), color="muted", width=0.6)
    x0 = u * LOW - 0.6
    c.segment((x0 - 1.9, 1.55), (u * HIGH + 0.45, 1.55), color="light", width=0.6)
    c.label((x0, 1.9), "m", pos="left", size="footnotesize", color="muted")
    c.label((x0, y), r"h^0(\mathcal{O}_C(m))", pos="left", size="small", color="series1")
    c.label((x0, -y), r"h^1(\mathcal{O}_C(m))", pos="left", size="small", color="series2")
    c.point((u / 2, 0), color="ink", r=2.2)
