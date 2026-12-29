"""F10, Chapter 4, fig:gira-opening. Five categories and the two tests of Giraud's theorem.

The sum test asks that sums be disjoint and stable under pullback; the quotient test asks that each epi be the
coequalizer of its kernel pair. The program checks the sum test for finite sets and for finite graphs on small
instances: the injections are one to one, their images are disjoint, and for each map f into a sum the pullbacks of
the injections along f split the domain. For abelian groups it pulls back the sum Z/3 + Z/3 along the diagonal and
finds that the two pullbacks are zero, so their sum has 1 element and not 3. The marks for spaces and for sheaves on
the line record Sections 4.2 and 4.3.
"""

from itertools import product

from mhb.figlib import FULL, figure


def sum_test_sets(n1, n2, ny):
    """The sum of sets of sizes n1, n2, and all maps from a set of size ny into it."""
    S = [(1, x) for x in range(n1)] + [(2, x) for x in range(n2)]
    for k, n in ((1, n1), (2, n2)):
        assert len({(k, x) for x in range(n)}) == n          # the injection is one to one
    assert not ({s for s in S if s[0] == 1} & {s for s in S if s[0] == 2})
    for f in product(S, repeat=ny):
        parts = [{y for y in range(ny) if f[y][0] == k} for k in (1, 2)]
        assert parts[0] | parts[1] == set(range(ny)) and not parts[0] & parts[1]
    return True


def sum_test_graphs():
    """A graph is (V, E, s, t). The sum of two graphs is the sum at each stage; a map of graphs into the sum splits
    at both stages, and the two splittings agree, since an edge goes to the same side as its ends."""
    G1 = ([0, 1], [0], {0: 0}, {0: 1})                     # one edge 0 -> 1
    G2 = ([0], [0], {0: 0}, {0: 0})                        # one loop
    V = [(1, v) for v in G1[0]] + [(2, v) for v in G2[0]]
    E = [(1, e) for e in G1[1]] + [(2, e) for e in G2[1]]
    s = {(k, e): (k, (G1, G2)[k - 1][2][e]) for k, e in E}
    t = {(k, e): (k, (G1, G2)[k - 1][3][e]) for k, e in E}
    Y = ([0, 1], [0, 1], {0: 0, 1: 1}, {0: 1, 1: 1})       # a path with a loop at its end
    count = 0
    for fv in product(V, repeat=2):
        for fe in product(E, repeat=2):
            if all(s[fe[e]] == fv[Y[2][e]] and t[fe[e]] == fv[Y[3][e]] for e in Y[1]):
                count += 1
                for e in Y[1]:
                    assert fe[e][0] == fv[Y[2][e]][0] == fv[Y[3][e]][0]
    assert count > 0
    return True


def ab_diagonal(n=3):
    """The pullbacks of the injections of Z/n + Z/n along the diagonal, and the size of their sum."""
    pb1 = [a for a in range(n) if (a, a) in {(x, 0) for x in range(n)}]
    pb2 = [a for a in range(n) if (a, a) in {(0, x) for x in range(n)}]
    assert pb1 == [0] and pb2 == [0]
    return len(pb1) * len(pb2)                               # the sum of two groups is their product


assert sum_test_sets(2, 3, 3) and sum_test_sets(0, 2, 2)
assert sum_test_graphs()
AB_SUM = ab_diagonal()
assert AB_SUM == 1 and AB_SUM != 3

ROWS = [("sets", True, True), ("graphs", True, True), ("abelian groups", AB_SUM == 3, True),
        ("spaces", True, False), ("sheaves on the line", True, True)]

ALT = ("A table with five rows and two columns of marks. The rows are sets, graphs, abelian groups, spaces and "
       "sheaves on the line. The columns are the sum test and the quotient test. Each cell has a filled dot for a "
       "pass or a cross for a failure. Abelian groups have a cross in the sum column, spaces a cross in the "
       "quotient column, and all other cells have dots.")

XS = (3.2, 4.6)


def cross(c, p, r=0.13):
    x, y = p
    c.segment((x - r, y - r), (x + r, y + r), color="ink", width=1.1)
    c.segment((x - r, y + r), (x + r, y - r), color="ink", width=1.1)


@figure("f10-gira-opening", size=(FULL * 0.7, 2.1), alt=ALT)
def opening(c):
    c.view(-0.2, 5.3, -0.55, 5.7)
    c.text((XS[0], 5.2), "sums", size="footnotesize")
    c.text((XS[1], 5.2), "quotients", size="footnotesize")
    c.segment((0, 4.75), (5.2, 4.75), color="muted", width=0.5)
    for i, (name, a, b) in enumerate(ROWS):
        y = 4 - i
        c.text((0, y), name, pos="right", size="footnotesize", gap=0.0)
        for x, ok in zip(XS, (a, b)):
            if ok:
                c.point((x, y), color="accent", r=3.0)
            else:
                cross(c, (x, y))
