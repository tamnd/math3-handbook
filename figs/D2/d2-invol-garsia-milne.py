"""D2, Chapter 1, fig:invol-garsia-milne. The chain of the involution principle for one fixed point.

A and B are both the family of the subsets of [5] with at most two elements, with the sign (-1)^|S|. The involution
alpha on A toggles 5 and the involution beta on B toggles 1, each when the result has at most two elements. Their
fixed points are the 2-subsets without 5 and the 2-subsets without 1. The bijection f: A -> B adds 2 modulo 5 to each
element, on the labels 1 to 5, and keeps the sign. The method: the program runs the chain of the Garsia-Milne
principle from every fixed point of alpha, checks that each chain ends at a fixed point of beta and that the map is
a bijection, and draws the chain from {3, 4}, which is f, beta, f^-1, alpha, f and ends at {2, 5}.
"""

from itertools import combinations

from mhb.figlib import FULL, figure, style

N, M = 5, 2
FAM = [frozenset(s) for k in range(M + 1) for s in combinations(range(1, N + 1), k)]


def tog(e):
    def g(s):
        t = s ^ {e}
        return t if len(t) <= M else s
    return g


alpha, beta = tog(5), tog(1)


def f(s):
    return frozenset((x + 1) % N + 1 for x in s)


def finv(s):
    return frozenset((x - 3) % N + 1 for x in s)


assert all(finv(f(s)) == s and len(f(s)) == len(s) for s in FAM)


def chain(a):
    """The steps of the chain from a in Fix alpha: a list of (side, set, map used to get there)."""
    steps, b = [("A", a, "")], f(a)
    steps.append(("B", b, "f"))
    while beta(b) != b:
        b = beta(b)
        steps.append(("B", b, r"\beta"))
        a = finv(b)
        steps.append(("A", a, "f^{-1}"))
        a = alpha(a)
        steps.append(("A", a, r"\alpha"))
        b = f(a)
        steps.append(("B", b, "f"))
    return steps


FIXA = [s for s in FAM if alpha(s) == s]
ENDS = [chain(a)[-1][1] for a in FIXA]
assert len(set(ENDS)) == len(FIXA) == 6 and all(beta(b) == b for b in ENDS)
CHAIN = chain(frozenset({3, 4}))
assert [sorted(s) for _, s, _ in CHAIN] == [[3, 4], [1, 5], [5], [3], [3, 5], [2, 5]]

ALT = ("Two rows of sets, A on top and B below. From {3,4} in A an arrow labelled f goes down to {1,5} in B; an arrow "
       "labelled beta goes right to {5}; an arrow labelled f inverse goes up to {3}; an arrow labelled alpha goes "
       "right to {3,5}; an arrow labelled f goes down to {2,5}. The start {3,4} and the end {2,5} are circled as fixed "
       "points of alpha and of beta.")


def name(s):
    return r"\{" + ",".join(map(str, sorted(s))) + r"\}"


@figure("d2-invol-garsia-milne", size=(FULL, 1.3), alt=ALT)
def gm(c):
    ya, yb, gx = 1.0, 0.0, 1.0
    x, prev = 0.0, None
    cols = {"A": "series1", "B": "series2"}
    for i, (side, s, how) in enumerate(CHAIN):
        if prev is not None and prev[0] == side:
            x += gx
        p = (x, ya if side == "A" else yb)
        c.label(p, name(s), pos="center", color=cols[side])
        if i == 0 or i == len(CHAIN) - 1:
            c.circle(p, 0.3, color="ink", width=style.CTRL)
        if prev is not None:
            q = prev[1]
            if prev[0] == side:
                c.arrow((q[0] + 0.33, q[1]), (p[0] - 0.33, p[1]), color="ink", width=style.VECTOR)
                c.label(((q[0] + p[0]) / 2, q[1]), how, pos="above", size="footnotesize")
            else:
                d = -1 if side == "B" else 1
                c.arrow((q[0], q[1] + d * 0.22), (p[0], p[1] - d * 0.22),
                        color="ink", width=style.VECTOR)
                c.label((q[0], (q[1] + p[1]) / 2), how, pos="right", size="footnotesize")
        prev = (side, p)
    c.text((-0.6, ya), "$A$", pos="left", color="series1")
    c.text((-0.6, yb), "$B$", pos="left", color="series2")
