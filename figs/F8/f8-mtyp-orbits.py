"""F8 Chapter 7, fig:mtyp-orbits. A small set A and some orbits of Aut(U/A).

The picture is a scheme. It draws the set A, an orbit of one point (a point of dcl(A)), an orbit of three points (a
point of acl(A)), two infinite orbits of which it draws nine and seven points, and a shaded set definable over A that
is the union of the finite orbit and one infinite orbit. The program checks that the shaded set contains each point
of these two orbits and no point of the other orbits, and that the orbits do not meet A or each other.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure, tint

DCL = [(1.6, 2.2)]
ACL = [(3.4 + 0.42 * cos(2 * pi * k / 3 + pi / 2), 1.0 + 0.42 * sin(2 * pi * k / 3 + pi / 2)) for k in range(3)]
INF1 = [(5.0 + 0.45 * k, 1.0 + 0.35 * sin(0.9 * k)) for k in range(9)]
INF2 = [(5.0 + 0.5 * k, 2.55 + 0.2 * cos(1.1 * k)) for k in range(7)]
A = [(0.6, 0.7), (1.0, 1.05), (1.25, 0.6)]
SHADE = [(2.7, 0.25), (9.3, 0.25), (9.3, 1.75), (2.7, 1.75)]


def within(p, poly):
    xs, ys = [q[0] for q in poly], [q[1] for q in poly]
    return min(xs) < p[0] < max(xs) and min(ys) < p[1] < max(ys)


assert all(within(p, SHADE) for p in ACL + INF1)
assert not any(within(p, SHADE) for p in DCL + INF2 + A)
ALL = A + DCL + ACL + INF1 + INF2
assert all(((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5 > 0.3 for i, p in enumerate(ALL) for q in ALL[:i])

ALT = ("A large rounded box U. On the left a small ellipse A with three points. Above it a single point labeled "
       "dcl(A), an orbit of one element. Next a dashed circle with three points, a finite orbit in acl(A). On the "
       "right two long rows of points, infinite orbits. A shaded band, the set defined by a formula over A, contains "
       "the three points and the lower row, and no other point.")


@figure("f8-mtyp-orbits", size=(FULL * 0.8, 2.3), alt=ALT)
def orbits(c):
    c.rounded_rect(0, -0.2, 10.0, 3.3, 0.3, color="ink", width=0.7)
    c.label((10.0, 3.3), r"\mathbb{U}", pos="below left", gap=5)
    c.polygon(SHADE, fill=tint("accent", 0.86), color=tint("accent", 0.5), width=0.6)
    c.label((9.3, 0.25), r"\varphi(\mathbb{U}),\ \varphi \text{ over } A", pos="above left", size="footnotesize",
            gap=2)
    ell = [(0.95 + 0.6 * cos(2 * pi * t / 40), 0.8 + 0.45 * sin(2 * pi * t / 40)) for t in range(41)]
    c.polygon(ell, color="ink", width=0.6)
    c.label((0.95, 1.25), "A", pos="above", size="footnotesize", gap=2)
    for p in A:
        c.point(p, r=1.6)
    c.point(DCL[0], r=2.2, color="accent")
    c.label(DCL[0], r"\operatorname{dcl}(A)", pos="above", size="footnotesize", gap=4)
    c.circle((3.4, 1.0), 0.65, color="muted", width=0.6, dash="dashed")
    for p in ACL:
        c.point(p, r=2.0, color="accent")
    c.label((3.4, 1.65), r"\operatorname{acl}(A)", pos="above", size="footnotesize", gap=3)
    for row in (INF1, INF2):
        for p in row:
            c.point(p, r=1.8)
        c.label((row[-1][0] + 0.35, row[-1][1]), r"\cdots", pos="right", size="footnotesize", gap=1)
    c.text((6.5, 3.05), "infinite orbits", pos="center", size="footnotesize")
