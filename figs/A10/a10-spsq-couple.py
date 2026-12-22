"""A10, Chapter 8, fig:spsq-couple. An exact couple and its derived couple.

The program derives the Bockstein couple of the complex Z -> Z, multiplication by 4, for the prime 2, and checks the
exactness of the derived couple.
"""

from mhb.figlib import FULL, figure

D = range(4)
E = [(a, b) for a in range(2) for b in range(2)]                 # a e + b f
i = {x: 2 * x % 4 for x in D}
j = {x: (0, x % 2) for x in D}
k = {e: 2 * e[0] for e in E}
assert {i[x] for x in D} == {x for x in D if j[x] == (0, 0)}
assert set(j.values()) == {e for e in E if k[e] == 0} and set(k.values()) == {x for x in D if i[x] == 0}
d = {e: j[k[e]] for e in E}
assert set(d.values()) == {(0, 0)}                               # so E' = E
D1 = {i[x] for x in D}
i1 = {y: i[y] for y in D1}
j1 = {i[x]: j[x] for x in D}
assert all(j1[i[x]] == j[x] for x in D)
assert set(i1.values()) == {y for y in D1 if j1[y] == (0, 0)} and set(j1.values()) == {e for e in E if k[e] == 0}
assert set(k.values()) == {y for y in D1 if i1[y] == 0}

ALT = ("Two triangles. The left one has D at both upper corners and E below. The arrow i goes from the left D to the right "
       "D, j from the right D down to E, and k from E up to the left D. A gray arrow leads to the right triangle, with D "
       "prime at both upper corners and E prime below, and the arrows i prime, j prime and k prime. The arrow j prime is "
       "colored. Beside it is the rule j prime of i x is the class of j x, and beside k prime the rule k prime of the "
       "class of e is k e.")


@figure("a10-spsq-couple", size=(FULL, 2.2), alt=ALT)
def couple(c):
    for x, s, col in ((0.0, "", "ink"), (6.6, "'", "accent")):
        a, b, e = (x, 2.2), (x + 3.0, 2.2), (x + 1.5, 0.0)
        c.label(a, "D" + s, pos="center")
        c.label(b, "D" + s, pos="center")
        c.label(e, "E" + s, pos="center")
        for p, q, n, off, cc in ((a, b, "i" + s, (0, 0.28), "ink"), (b, e, "j" + s, (0.3, -0.12), col),
                                 (e, a, "k" + s, (-0.3, -0.12), "ink")):
            f = 0.36 / ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
            c.arrow((p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1])),
                    (q[0] - f * (q[0] - p[0]), q[1] - f * (q[1] - p[1])), color=cc, width=1.2 if cc == "accent" else 0.8)
            c.label(((p[0] + q[0]) / 2 + off[0], (p[1] + q[1]) / 2 + off[1]), n, pos="center", color=cc)
    c.arrow((4.0, 1.1), (5.2, 1.1), color="muted", width=0.8)
    c.label((8.1, 2.95), "D' = iD", pos="center", size="footnotesize")
    c.label((9.4, 0.55), "j'(ix) = [jx]", pos="right", size="footnotesize", color="accent")
    c.label((6.8, 0.55), "k'[e] = ke", pos="left", size="footnotesize")
    c.label((8.1, -0.55), r"E' = \ker d / \operatorname{im} d", pos="center", size="footnotesize")
    c.label((1.5, -0.55), "d = jk", pos="center", size="footnotesize")
