"""D4, Chapter 8, fig:corr-four-functions. The four functions on the subsets of {1, 2}, checked at each pair.

The four functions are alpha = f, beta = g, gamma = fg and delta = 1, with the increasing functions f = (1, 2, 2, 3)
and g = (1, 1, 3, 3) on the sets (empty, 1, 2, 12). Panel (a) gives (alpha, beta, gamma, delta) at each set. Panel
(b) has a row for each set S and a column for each set T; the cell shows alpha(S) beta(T) <= gamma(S | T) delta(S & T),
in the accent when the two sides are equal. The method: the program checks the hypothesis at all 16 pairs, counts 6
pairs with equality, and checks the conclusion for A = B = all four sets: alpha(A) beta(B) = 8 * 8 = 64 and
gamma(A v B) delta(A ^ B) = 18 * 4 = 72.
"""

from mhb.figlib import FULL, figure, style

SETS = [frozenset(s) for s in ([], [1], [2], [1, 2])]
F = dict(zip(SETS, (1, 2, 2, 3)))
G = dict(zip(SETS, (1, 1, 3, 3)))
ALPHA, BETA = F, G
GAMMA = {s: F[s] * G[s] for s in SETS}
DELTA = {s: 1 for s in SETS}
for h in (F, G):
    assert all(h[s] <= h[t] for s in SETS for t in SETS if s <= t)
CELLS = {(s, t): (ALPHA[s] * BETA[t], GAMMA[s | t] * DELTA[s & t]) for s in SETS for t in SETS}
assert all(lhs <= rhs for lhs, rhs in CELLS.values())
assert sum(lhs == rhs for lhs, rhs in CELLS.values()) == 6
assert sum(ALPHA.values()) * sum(BETA.values()) == 8 * 8 == 64
assert sum(GAMMA.values()) * sum(DELTA.values()) == 18 * 4 == 72
POS = dict(zip(SETS, ((0, 0), (-1, 1), (1, 1), (0, 2))))


def name(s):
    return r"\emptyset" if not s else "".join(str(i) for i in sorted(s))


ALT = ("(a) A diamond of four dots, the subsets of {1, 2}, labeled with four numbers each: (1, 1, 1, 1) at the "
       "empty set, (2, 1, 2, 1) at 1, (2, 3, 6, 1) at 2 and (3, 3, 9, 1) at 12. (b) A 4 by 4 table of "
       "inequalities, one for each pair of sets, such as 2 <= 6; all 16 hold, and 6 of them are equalities.")


@figure("d4-corr-four-functions", size=(FULL, 2.3), panels=2, share=False, ratios=(0.8, 1.2), alt=ALT)
def four(a, b):
    for s in SETS:
        for t in SETS:
            if s < t and len(t) == len(s) + 1:
                a.segment(POS[s], POS[t], color="muted", width=style.CTRL)
    for s in SETS:
        x, y = POS[s]
        a.point((x, y), r=2.4)
        side = "below" if not s else "above" if len(s) == 2 else "above left" if 1 in s else "above right"
        a.label((x, y), f"{name(s)}\\colon ({ALPHA[s]}, {BETA[s]}, {GAMMA[s]}, {DELTA[s]})", pos=side,
                size="scriptsize", gap=4)
    a.label((0, 3.0), r"(\alpha, \beta, \gamma, \delta)", pos="center", size="footnotesize")
    a.caption = "the four functions"
    for i, s in enumerate(SETS):
        b.label((-0.9, -i), f"S = {name(s)}", pos="center", size="scriptsize")
        b.label((i * 1.3, 0.9), f"T = {name(s)}", pos="center", size="scriptsize")
    for (s, t), (lhs, rhs) in CELLS.items():
        i, j = SETS.index(s), SETS.index(t)
        b.label((j * 1.3, -i), f"{lhs} \\le {rhs}", pos="center", size="scriptsize",
                color="accent" if lhs == rhs else "ink")
    b.segment((-0.4, 0.5), (4.3, 0.5), color="muted", width=style.CTRL)
    b.segment((-0.4, 0.5), (-0.4, -3.5), color="muted", width=style.CTRL)
    b.caption = "the hypothesis at each pair"
