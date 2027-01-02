"""D6, Chapter 5, fig:qsym-compositions. The subsets of {1, 2, 3} and the compositions of 4.

The program maps each subset D of {1, 2, 3} to the composition of 4 whose partial sums below 4 form D, checks that
the map is a bijection onto the 8 compositions of 4, and checks that D is a subset of E exactly when the composition
of E refines the composition of D.
"""

from itertools import combinations

from mhb.figlib import FULL, figure

N = 4
SUBSETS = [frozenset(s) for k in range(N) for s in combinations(range(1, N), k)]


def comp(d):
    cuts = [0] + sorted(d) + [N]
    return tuple(b - a for a, b in zip(cuts, cuts[1:]))


def refines(beta, alpha):
    """beta refines alpha if beta comes from alpha by cutting parts."""
    sums = {sum(beta[:i]) for i in range(len(beta) + 1)}
    return all(sum(alpha[:i]) in sums for i in range(len(alpha) + 1))


assert len({comp(d) for d in SUBSETS}) == 2 ** (N - 1)
assert all((d <= e) == refines(comp(e), comp(d)) for d in SUBSETS for e in SUBSETS)


def pos(d):
    row = [s for s in SUBSETS if len(s) == len(d)]
    k = row.index(d)
    return ((k - (len(row) - 1) / 2) * 0.62, len(d) * 0.42)


def name_set(d):
    return r"\varnothing" if not d else r"\{" + ",".join(map(str, sorted(d))) + r"\}"


def name_comp(d):
    return "".join(map(str, comp(d)))


ALT = ("Two diagrams of the same shape, side by side. Left: the subsets of {1, 2, 3} in four rows, from the "
       "empty set at the bottom through {1}, {2}, {3} and {1,2}, {1,3}, {2,3} to {1,2,3} at the top, with a line "
       "from each set to each set with one more element. Right: the compositions of 4 at the same places: 4 at the "
       "bottom, then 13, 22, 31, then 112, 121, 211, then 1111 at the top.")


@figure("d6-qsym-compositions", size=(FULL, 1.9), panels=2, alt=ALT)
def compositions(a, b):
    for c, name in ((a, name_set), (b, name_comp)):
        for d in SUBSETS:
            for e in SUBSETS:
                if d < e and len(e) == len(d) + 1:
                    p, q = pos(d), pos(e)
                    t0, t1 = 0.3, 0.7
                    c.segment((p[0] + t0 * (q[0] - p[0]), p[1] + t0 * (q[1] - p[1])),
                              (p[0] + t1 * (q[0] - p[0]), p[1] + t1 * (q[1] - p[1])), color="muted", width=0.5)
            c.label(pos(d), name(d), pos="center", size="small")
    a.text((0, -0.3), r"subsets of $\{1, 2, 3\}$", size="small")
    b.text((0, -0.3), "compositions of 4", size="small")
