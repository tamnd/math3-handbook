"""F10, Chapter 7, fig:gmor-chain-point. The points of presheaves on the chain, and the point at infinity.

The chain has the stages 0, 1, 2, ... and an arrow m -> n when m >= n. A point of presheaves on a poset is a filter of
the poset as a category: a nonempty set F such that k in F and k -> j give j in F, and any two members of F have a
common source in F. On the finite chain {0, ..., 11} the program lists all 4096 subsets and checks that the filters
are exactly the initial segments {0, ..., n}. The presheaf P(n) = {0, ..., n}, with the inclusions, has the stalk
P(n) at the filter {0, ..., n}; the program checks that the stalks grow by one point at each step.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, tint

L = 12
STAGES = range(L)


def arrow(m, n):
    return m >= n


def is_filter(F):
    if not F:
        return False
    up = all(j in F for k in F for j in STAGES if arrow(k, j))
    common = all(any(arrow(m, k1) and arrow(m, k2) for m in F) for k1 in F for k2 in F)
    return up and common


FILTERS = [set(F) for r in range(L + 1) for F in combinations(STAGES, r) if is_filter(set(F))]
assert sorted(sorted(F) for F in FILTERS) == sorted(list(range(n + 1)) for n in STAGES)


def stalk(F):
    """The colimit of P over the filter F: the union of the sets P(n) = {0, ..., n} for n in F."""
    return set().union(*({*range(n + 1)} for n in F))


SIZES = [len(stalk(set(range(n + 1)))) for n in STAGES]
assert SIZES == [n + 1 for n in STAGES]

SHOWN = 5
ALT = ("A row of dots with the labels 4, 3, 2, 1, 0 from left to right and dots before them, joined by arrows that "
       "point to the right. Under the row there are horizontal bars: the shortest bar covers only 0, the next covers "
       "1 and 0, and so on, and the lowest bar runs from the far left to 0 and is marked p infinity. Above each stage "
       "n there is a column of n plus 1 small dots, the set P of n; above the dots on the left there is the label "
       "N, the stalk at p infinity.")


def x(n):
    return 2 * (SHOWN - 1 - n) + 1.0


@figure("f10-gmor-chain-point", size=(FULL * 0.9, 2.6), alt=ALT)
def chain_point(c):
    c.view(-1.6, 10.2, -3.6, 3.2)
    for n in range(SHOWN):
        c.point((x(n), 0.0), label=str(n), pos="below right", gap=3)
        for k in range(n + 1):
            c.point((x(n), 0.4 + 0.45 * k), r=1.1, color="accent")
        if n + 1 < SHOWN:
            c.arrow((x(n + 1) + 0.2, 0.0), (x(n) - 0.2, 0.0), color="muted")
    c.arrow((-1.2, 0.0), (x(SHOWN - 1) - 0.2, 0.0), color="muted", dash="dashed")
    c.label((-0.6, 0.0), "\\cdots", pos="above", gap=3)
    c.label((-0.6, 2.2), "\\mathbb{N}", pos="center", color="accent")
    c.label((x(0) + 0.55, 0.6), "P(n)", pos="right", color="accent", size="footnotesize")
    for n in range(SHOWN):
        y = -0.6 - 0.45 * n
        c.segment((x(n) - 0.25, y), (x(0) + 0.25, y), color="ink", width=2.2)
        c.label((x(0) + 0.3, y), f"\\{{0, \\ldots, {n}\\}}" if n else "\\{0\\}", pos="right", size="footnotesize")
    y = -0.6 - 0.45 * SHOWN
    c.segment((-1.2, y), (x(0) + 0.25, y), color="accent", width=2.2)
    c.label((x(0) + 0.3, y), "p_\\infty", pos="right", color="accent", size="footnotesize")
