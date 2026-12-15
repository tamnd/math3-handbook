"""F2, Chapter 2, fig:bool-lindenbaum. The 16 elements of the Lindenbaum algebra of {p, q}, one formula for each class,
in five levels by the number of 1s in the truth table, with a line for each covering pair.

The program evaluates each formula on the four assignments, checks that the 16 tables are distinct, and draws a line
from phi up to psi when phi entails psi and the table of psi has one more 1. It checks that there are 32 such lines.
"""

import itertools

from mhb.figlib import WIDE, figure

ASSIGN = [(1, 1), (1, 0), (0, 1), (0, 0)]
# (TeX, function of p and q)
FORMULAS = [
    (r"\bot", lambda p, q: 0),
    (r"p \wedge q", lambda p, q: p & q),
    (r"p \wedge \neg q", lambda p, q: p & (1 - q)),
    (r"\neg p \wedge q", lambda p, q: (1 - p) & q),
    (r"\neg p \wedge \neg q", lambda p, q: (1 - p) & (1 - q)),
    (r"p", lambda p, q: p),
    (r"q", lambda p, q: q),
    (r"p \leftrightarrow q", lambda p, q: int(p == q)),
    (r"\neg (p \leftrightarrow q)", lambda p, q: int(p != q)),
    (r"\neg q", lambda p, q: 1 - q),
    (r"\neg p", lambda p, q: 1 - p),
    (r"p \vee q", lambda p, q: p | q),
    (r"q \to p", lambda p, q: p | (1 - q)),
    (r"p \to q", lambda p, q: (1 - p) | q),
    (r"\neg p \vee \neg q", lambda p, q: (1 - p) | (1 - q)),
    (r"\neg \bot", lambda p, q: 1),
]
TABLES = [tuple(f(p, q) for p, q in ASSIGN) for _, f in FORMULAS]
assert len(set(TABLES)) == 16
LEVELS = [[i for i, t in enumerate(TABLES) if sum(t) == k] for k in range(5)]
assert [len(L) for L in LEVELS] == [1, 4, 6, 4, 1]
EDGES = [(i, j) for i, j in itertools.permutations(range(16), 2)
         if sum(TABLES[j]) == sum(TABLES[i]) + 1 and all(a <= b for a, b in zip(TABLES[i], TABLES[j]))]
assert len(EDGES) == 32

# x position: the sum of a weight for each row with value 1, so that each level is ordered as in a 4-cube
WEIGHT = [-3.0, -1.0, 1.0, 3.0]
POS = {}
for k, L in enumerate(LEVELS):
    order = sorted(L, key=lambda i: (sum(w for w, b in zip(WEIGHT, TABLES[i]) if b), TABLES[i]))
    gap = 1.55
    for n, i in enumerate(order):
        POS[i] = ((n - (len(order) - 1) / 2) * gap, k * 1.0)

ALT = ("Sixteen formulas in p and q in five levels. At the bottom is falsum. Above it are the four conjunctions p and "
       "q, p and not q, not p and q, not p and not q. The middle level has p, q, p if and only if q, its negation, "
       "not q and not p. Above it are p or q, q implies p, p implies q, and not p or not q. At the top is not falsum. "
       "Thirty-two lines join each formula to the formulas one level up that it entails.")


@figure("f2-bool-lindenbaum", size=(WIDE, 2.6), alt=ALT)
def lindenbaum(c):
    for i, j in EDGES:
        c.segment(POS[i], POS[j], color="muted", width=0.4)
    for i, (tex, _) in enumerate(FORMULAS):
        x, y = POS[i]
        w = 0.62
        end = i in (0, 15)
        c.rounded_rect(x - w, y - 0.17, x + w, y + 0.17, 0.08, color="accent" if end else "ink", width=0.4,
                       fill="white")
        c.label((x, y), tex, pos="center", size="footnotesize", color="accent" if end else "ink")
