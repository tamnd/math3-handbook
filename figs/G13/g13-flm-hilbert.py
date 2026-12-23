"""G13, Chapter 11, fig:flm-hilbert. The number of standard monomials of degree m for curves and their flat limits."""

from itertools import product

from mhb.figlib import figure

P, TOP = 10007, 5                                     # we count over the field with P elements, up to the degree TOP


def mono(m):
    """The exponents of w, x, y, z of the degree m."""
    return [e for e in product(range(m + 1), repeat=4) if sum(e) == m]


def standard(gens, m):
    """The number of monomials of degree m that are not leading monomials of the ideal: monomials without a pivot."""
    place = {e: i for i, e in enumerate(mono(m))}
    pivots = {}
    for g in gens:
        d = sum(next(iter(g)))
        for f in mono(m - d) if m >= d else []:
            row = [0] * len(place)
            for e, c in g.items():
                row[place[tuple(i + j for i, j in zip(e, f, strict=True))]] = c % P
            for i in range(len(row)):
                if row[i] == 0:
                    continue
                if i not in pivots:
                    u = pow(row[i], -1, P)
                    pivots[i] = [u * r % P for r in row]
                    break
                row = [(r - row[i] * s) % P for r, s in zip(row, pivots[i], strict=True)]
    return len(place) - len(pivots)


def cubic(a):
    """z^2 - a^2 w(x + w), xz - ayw, yz - ax(x + w), y^2 w - x^2(x + w)."""
    return [{(0, 0, 0, 2): 1, (1, 1, 0, 0): -a * a, (2, 0, 0, 0): -a * a}, {(0, 1, 0, 1): 1, (1, 0, 1, 0): -a},
            {(0, 0, 1, 1): 1, (0, 2, 0, 0): -a, (1, 1, 0, 0): -a}, {(1, 0, 2, 0): 1, (0, 3, 0, 0): -1, (1, 2, 0, 0): -1}]


def lines(t):
    """xy, x(z - tw), yz, z(z - tw)."""
    return [{(0, 1, 1, 0): 1}, {(0, 1, 0, 1): 1, (1, 1, 0, 0): -t}, {(0, 0, 1, 1): 1}, {(0, 0, 0, 2): 1, (1, 0, 0, 1): -t}]


Z = {(0, 0, 0, 1): 1}
MS = range(1, TOP + 1)
SPACE = [standard(cubic(1), m) for m in MS]
PLANE = [standard([Z, cubic(0)[3]], m) for m in MS]
SKEW = [standard(lines(1), m) for m in MS]
CROSS = [standard([Z, lines(0)[0]], m) for m in MS]
assert SPACE == [standard(cubic(0), m) for m in MS] == [3 * m + 1 for m in MS] and PLANE == [3 * m for m in MS]
assert SKEW == [standard(lines(0), m) for m in MS] == [2 * m + 2 for m in MS] and CROSS == [2 * m + 1 for m in MS]
ALT = ("Two charts over the degrees 1 to 5. Left, full points at the values 4, 7, 10, 13, 16, each inside a ring, and below them hollow "
       "points at 3, 6, 9, 12, 15. Right, full points in rings at 4, 6, 8, 10, 12, and hollow points at 3, 5, 7, 9, 11.")
S = 0.24                                              # the scale of the vertical axis


@figure("g13-flm-hilbert", size=(4.6, 2.6), panels=2, alt=ALT)
def hilbert(a, b):
    for c, top, low, one, two in ((a, SPACE, PLANE, "3m + 1", "3m"), (b, SKEW, CROSS, "2m + 2", "2m + 1")):
        c.segment((0, 0), (5.6, 0), color="ink", width=0.6, arrow="->")
        c.segment((0, 0), (0, 17.5 * S), color="ink", width=0.6, arrow="->")
        c.label((5.6, 0), "m", pos="right", gap=3)
        for m in MS:
            c.tick((m, 0))
            c.label((m, 0), str(m), pos="below", gap=4, size="footnotesize")
        for v in (4, 8, 12, 16):
            c.segment((0, v * S), (5.4, v * S), color="light", width=0.4)
            c.label((0, v * S), str(v), pos="left", gap=4, size="footnotesize")
        for m, u, v in zip(MS, top, low, strict=True):
            c.point((m, u * S), color="accent", r=2.0)
            c.circle((m, u * S), 0.17, color="accent", width=0.8)
            c.point((m, v * S), color="ink", hollow=True, r=2.2)
        c.label((3, top[2] * S), one, pos="above left", gap=7, size="footnotesize", color="accent", halo=True)
        c.label((3, low[2] * S), two, pos="below right", gap=6, size="footnotesize")
