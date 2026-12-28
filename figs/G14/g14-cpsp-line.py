"""G14, Chapter 3, fig:cpsp-line. The numbers h^0 and h^1 of O(m) on the projective line for m from -5 to 3.

The program counts monomials with exponents at least 0 and at most -1, and checks the symmetry m -> -2 - m.
"""

from mhb.figlib import FULL, figure

LOW, HIGH = -5, 3


def count(m, good):
    return sum(1 for a in range(-20, 21) if good(a) and good(m - a))


H0 = {m: count(m, lambda e: e >= 0) for m in range(LOW, HIGH + 1)}
H1 = {m: count(m, lambda e: e <= -1) for m in range(LOW, HIGH + 1)}
assert list(H0.values()) == [0, 0, 0, 0, 0, 1, 2, 3, 4]
assert all(H1[m] == H0[-2 - m] for m in H0)

ALT = ("Points over m from -5 to 3. The dots for h^0 are 0 up to m = -1 and then 1, 2, 3, 4. The rings for h^1 are "
       "4, 3, 2, 1 for m = -5 to -2 and then 0. The dashed vertical line m = -1 is the axis of symmetry.")


@figure("g14-cpsp-line", size=(FULL, 2.5), alt=ALT)
def line(c):
    for y in range(1, 5):
        c.segment((LOW - 0.4, y), (HIGH + 0.4, y), color="light", width=0.5)
        c.label((LOW - 0.6, y), str(y), pos="left", size="footnotesize", color="muted")
    c.segment((LOW - 0.4, 0), (HIGH + 0.4, 0), color="muted", width=0.7)
    c.label((LOW - 0.6, 0), "0", pos="left", size="footnotesize", color="muted")
    c.segment((-1, -0.25), (-1, 4.3), color="muted", width=0.8, dash="dashed")
    for m in range(LOW, HIGH + 1):
        c.point((m, H1[m]), color="series2", hollow=True, r=3.4)
        c.point((m, H0[m]), color="series1", r=2.0)
        c.label((m, -0.25), str(m), pos="below", size="footnotesize")
    c.label((HIGH + 0.45, -0.3), "m", pos="below", size="small")
    c.label((2.0, 3.3), r"h^0(\mathcal{O}(m))", pos="left", color="series1", size="small")
    c.label((-4.0, 3.3), r"h^1(\mathcal{O}(m))", pos="right", color="series2", size="small")
