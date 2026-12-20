"""T4, Chapter 5, fig:tdsc-real-test.

The real test on y^2 = x^3 - 36x, with roots e = (0, 6, -6). Top: the oval over [-6, 0] and the branch over
[6, oo). Below: for each sign pair (d1, d2), the set of real x where x - e1 = x, x - e2 = x - 6 and x - e3 = x + 6
have the signs of d1, d2 and d1 d2. The pair (+, +) gives x > 6 and (-, -) gives -6 < x < 0, the x-ranges of the
branch and the oval. The pairs (+, -) and (-, +) give the empty set.

The method: the program samples x on a fine grid avoiding the roots, keeps the x where the three signs match, and
checks that the kept sets are (6, oo), empty, empty and (-6, 0), and that x^3 - 36x > 0 exactly on their union.
"""

import math

from mhb.figlib import FULL, figure

E = (0, 6, -6)
XS = [-9.0 + 0.005 * k + 0.0013 for k in range(3800)]
X1 = 10.0


def sign(t):
    return 1 if t > 0 else -1


def kept(d1, d2):
    return [x for x in XS if (sign(x - E[0]), sign(x - E[1]), sign(x - E[2])) == (d1, d2, d1 * d2)]


SETS = {(d1, d2): kept(d1, d2) for d1 in (1, -1) for d2 in (1, -1)}
pp, mm = SETS[(1, 1)], SETS[(-1, -1)]
assert SETS[(1, -1)] == [] and SETS[(-1, 1)] == []
assert pp == [x for x in XS if x > 6] and mm == [x for x in XS if -6 < x < 0]
assert sorted(pp + mm) == [x for x in XS if x ** 3 - 36 * x > 0]

YS = 6.0      # the curve is drawn with y divided by YS, above the rows
Y0 = 5.0


def oval(a, b, n=160):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 - 36 * x, 0))) for x in xs]
    return top + [(x, -y) for x, y in reversed(top)][1:]


def branch(a, b, n=200):
    xs = [a + (b - a) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(x, math.sqrt(max(x ** 3 - 36 * x, 0))) for x in xs]
    return [(x, -y) for x, y in reversed(top)] + top[1:]


ALT = ("Top: the curve y^2 = x^3 - 36x, an oval over x from -6 to 0 and a branch from x = 6 to the right. Below, "
       "four number lines labelled (+, +), (+, -), (-, +) and (-, -). The first has a thick segment from 6 to the "
       "right edge, under the branch. The second and third are empty. The fourth has a thick segment from -6 to 0, "
       "under the oval. Dashed vertical lines mark x = -6, 0 and 6.")


@figure("t4-tdsc-real-test", size=(FULL, 3.0), aspect="auto", alt=ALT)
def real_test(c):
    c.view(-11.6, 11.0, -3.4, 7.9)
    c.arrow((-9.2, Y0), (X1 + 0.4, Y0), color="ink", label="x", pos="right")
    c.curve([(x, Y0 + y / YS) for x, y in oval(-6.0, 0.0)])
    c.curve([(x, Y0 + y / YS) for x, y in branch(6.0, 8.3)])
    for e in (-6, 0, 6):
        c.segment((e, -2.9), (e, Y0), color="muted", dash="dashed", width=0.5)
        c.label((e, -2.9), str(e), pos="below", size="footnotesize")
    rows = [((1, 1), 1.4), ((1, -1), 0.3), ((-1, 1), -0.8), ((-1, -1), -1.9)]
    for (d1, d2), y in rows:
        c.segment((-9.0, y), (X1, y), color="light", width=0.6)
        s = "(" + ("+" if d1 > 0 else "-") + ", " + ("+" if d2 > 0 else "-") + ")"
        c.label((-9.2, y), s, pos="left")
        xs = SETS[(d1, d2)]
        if xs:
            c.segment((min(xs), y), (max(xs), y), color="accent", width=2.4)
        else:
            c.text((-4.5, y), "empty", pos="above", size="footnotesize", color="muted")
