"""G25, Chapter 6, fig:ndpl-spread. The spread of F_2^4 of Example 3.7 and the parallel class of one member.

The vector (a, b) of F_4^2 is the number 4a + b, and the sum of two vectors is the sum of binary digits without a
carry. The program checks that the five members partition the nonzero vectors and that the four rows on the right are
the cosets of the member {0, 7, 9, 14}.
"""

from mhb.figlib import FULL, figure

MEMBERS = [(1, 2, 3), (4, 8, 12), (5, 10, 15), (6, 11, 13), (7, 9, 14)]
assert sorted(v for m in MEMBERS for v in m) == list(range(1, 16))
for m in MEMBERS:
    assert m[0] ^ m[1] == m[2]
BASE = (0, 7, 9, 14)
COSETS = [tuple(sorted(c ^ v for v in BASE)) for c in (0, 1, 2, 3)]
assert sorted(v for c in COSETS for v in c) == list(range(16))

ALT = ("Left: the point 0 in the middle and five arms, one colour each, with the other three vectors of each member: "
       "1 2 3, 4 8 12, 5 10 15, 6 11 13 and 7 9 14. Right: four parallel rows of four points, the cosets 0 7 9 14, "
       "1 6 8 15, 2 5 11 12 and 3 4 10 13 of the member 0 7 9 14.")

ANG = [90, 18, -54, -126, 162]


@figure("g25-ndpl-spread", size=(FULL * 0.85, 2.5), alt=ALT)
def plot(a):
    import math
    for k, m in enumerate(MEMBERS):
        c = "series%d" % (k + 1)
        u = (math.cos(math.radians(ANG[k])), math.sin(math.radians(ANG[k])))
        a.segment((0, 0), (3.3 * u[0], 3.3 * u[1]), color=c, width=1.1)
        for j, v in enumerate(m):
            p = ((1.1 + 1.0 * j) * u[0], (1.1 + 1.0 * j) * u[1])
            a.point(p, str(v), pos=ANG[k] + 90, r=2.0, color=c, lcolor="ink", size="footnotesize")
    a.point((0, 0), "0", pos=-100, r=2.2, size="footnotesize")
    x0 = 6.2
    for r, cos in enumerate(COSETS):
        y = 2.4 - 1.6 * r
        a.segment((x0 - 0.4, y), (x0 + 4.9, y), color="series5", width=1.1)
        for j, v in enumerate(cos):
            a.point((x0 + 1.5 * j, y), str(v), pos="above", r=2.0, color="series5", lcolor="ink", size="footnotesize")
