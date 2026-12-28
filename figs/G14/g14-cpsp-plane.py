"""G14, Chapter 3, fig:cpsp-plane. The numbers h^0 and h^2 of O(m) on the projective plane and the curve (m+2)(m+1)/2.

The program counts monomials and checks that both numbers lie on the curve.
"""

from mhb.figlib import FULL, figure

LOW, HIGH = -6, 3


def count(m, good):
    r = range(-15, 16)
    return sum(1 for a in r for b in r if good(a) and good(b) and good(m - a - b))


H0 = {m: count(m, lambda e: e >= 0) for m in range(LOW, HIGH + 1)}
H2 = {m: count(m, lambda e: e <= -1) for m in range(LOW, HIGH + 1)}
assert all(H0[m] + H2[m] == (m + 2) * (m + 1) // 2 for m in H0)
assert all(H2[m] == H0[-3 - m] for m in H0)
assert H0[-1] == H2[-1] == H0[-2] == H2[-2] == 0
S = 0.36        # the height of one unit

ALT = ("A parabola over m from -6 to 3 with its axis at m = -3/2. Filled points at m = 0, 1, 2, 3 have the heights 1, "
       "3, 6, 10. Hollow points at m = -3, -4, -5, -6 have the same heights. At m = -1 and m = -2 the points are at 0.")


@figure("g14-cpsp-plane", size=(FULL, 2.7), alt=ALT)
def plane(c):
    for y in (1, 3, 6, 10):
        c.segment((LOW - 0.4, S * y), (HIGH + 0.4, S * y), color="light", width=0.5)
        c.label((LOW - 0.6, S * y), str(y), pos="left", size="footnotesize", color="muted")
    c.segment((LOW - 0.4, 0), (HIGH + 0.4, 0), color="muted", width=0.7)
    c.label((LOW - 0.6, 0), "0", pos="left", size="footnotesize", color="muted")
    c.segment((-1.5, -0.25), (-1.5, S * 10.4), color="muted", width=0.8, dash="dashed")
    c.curve([(x / 40, S * (x / 40 + 2) * (x / 40 + 1) / 2) for x in range(40 * LOW - 6, 40 * HIGH + 7)],
            color="ink", width=0.8)
    for m in range(LOW, HIGH + 1):
        if H0[m] or m == -1:
            c.point((m, S * H0[m]), color="series1", r=2.6)
        else:
            c.point((m, S * H2[m]), color="series2", hollow=True, r=2.8)
        c.label((m, -0.25), str(m), pos="below", size="footnotesize")
    c.label((HIGH + 0.45, -0.3), "m", pos="below", size="small")
    c.label((1.7, S * 7.6), r"h^0(\mathcal{O}(m))", pos="left", color="series1", size="small")
    c.label((-4.7, S * 7.6), r"h^2(\mathcal{O}(m))", pos="right", color="series2", size="small")
