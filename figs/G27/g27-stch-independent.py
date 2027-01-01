"""G27, Chapter 3, fig:stch-independent. Eight pairs (F, family) that realize the eight patterns of three sets X_A.

The sets are A = {0}, B = {1} and C = {0, 1}, and the window is F = {0, 1}, so the traces are a = {0}, b = {1} and
c = {0, 1}. For each pattern (s_A, s_B, s_C) in {0, 1}^3 the family is the set of the traces with s = 1. The program
computes the membership of the pair (F, family) in X_A, X_B and X_C as "the trace is in the family" and checks that it
is the pattern, for all eight patterns, and that the eight pairs are distinct.
"""

from mhb.figlib import FULL, figure

F = frozenset({0, 1})
SETS = {"A": frozenset({0}), "B": frozenset({1}), "C": frozenset({0, 1})}
NAMES = {frozenset({0}): "a", frozenset({1}): "b", frozenset({0, 1}): "c"}
ORDER = ["A", "B", "C"]

COLS = []
for k in range(8):
    pattern = [(k >> i) & 1 for i in range(3)]
    family = frozenset(SETS[n] & F for n, s in zip(ORDER, pattern) if s)
    member = [int((SETS[n] & F) in family) for n in ORDER]
    assert member == pattern
    COLS.append((pattern, family))
assert len({fam for _, fam in COLS}) == 8


def fam_text(fam):
    if not fam:
        return r"\varnothing"
    return r"\{" + ", ".join(sorted(NAMES[s] for s in fam)) + r"\}"


ALT = ("A grid of dots with three rows, labelled X sub A, X sub B and X sub C, and eight columns. In each column some "
       "dots are filled and the others hollow, and the eight columns show all eight ways to fill three dots. Under each "
       "column is the family of traces of that pair, from the empty family to the family of a, b and c.")

X0, DX = 1.3, 0.95
YS = {"A": 1.6, "B": 1.0, "C": 0.4}


@figure("g27-stch-independent", size=(FULL * 0.9, 1.55), panels=1, alt=ALT)
def plot(c):
    for n in ORDER:
        c.label((0.55, YS[n]), "X_" + n, pos="center", size="footnotesize")
    for k, (pattern, fam) in enumerate(COLS):
        x = X0 + DX * k
        for n, s in zip(ORDER, pattern):
            c.point((x, YS[n]), r=2.2, color="accent", hollow=not s)
        c.label((x, -0.15), fam_text(fam), pos="center", size="scriptsize")
    c.view(0.1, X0 + DX * 7 + 0.5, -0.45, 1.9)
