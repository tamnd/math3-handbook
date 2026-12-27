"""D14, Chapter 11, fig:pcpg-graph. The constraint graph of a formula with three clauses and four variables.

The program checks that the assignment in the figure violates no edge, by the rule of ex:pcpg-formula-graph.
"""

from mhb.figlib import FULL, figure, tint

CLAUSES = [(1, 2, 3), (-1, -2, 4), (1, -3, -4)]
VALUE = {1: 1, 2: 0, 3: 0, 4: 1}
LETTER = [tuple(VALUE[abs(k)] for k in cl) for cl in CLAUSES]
EDGES = [(i, abs(k)) for i, cl in enumerate(CLAUSES) for k in cl]


def satisfied(i, x):
    letter, cl = LETTER[i], CLAUSES[i]
    good = any(b == (k > 0) for b, k in zip(letter, cl))
    return good and letter[[abs(k) for k in cl].index(x)] == VALUE[x]


assert len(EDGES) == 9 and all(satisfied(i, x) for i, x in EDGES)
assert ["".join(map(str, w)) for w in LETTER] == ["100", "101", "101"]

ALT = ("A graph with three vertices for clauses in the upper row and four vertices for variables in the lower row. Nine lines join each clause to its three variables: the first clause to x1, x2 and x3, the second to x1, x2 and x4, the third to x1, x3 and x4. "
       "Each clause is a rounded box with its literals, and above it is its letter in colour: 100, 101 and 101. Each variable is a circle with its name, and below it is its letter: x1 has 1, x2 has 0, x3 has 0 and x4 has 1. "
       "Each letter of a variable has two more places with stars, which are ignored. All nine constraints are satisfied.")


def lit(k):
    return rf"x_{k}" if k > 0 else rf"\neg x_{-k}"


@figure("d14-pcpg-graph", size=(FULL, 1.95), alt=ALT)
def draw(c):
    top = {0: (2.2, 3.0), 1: (7.0, 3.0), 2: (11.8, 3.0)}
    low = {k: (1.0 + 4.0 * (k - 1), 0.6) for k in VALUE}
    for i, x in EDGES:
        c.segment(top[i], low[x], width=0.9)
    for i, cl in enumerate(CLAUSES):
        x, y = top[i]
        c.rounded_rect(x - 1.55, y - 0.32, x + 1.55, y + 0.32, 0.15, width=0.9, fill=tint("accent", 0.88))
        c.label((x, y), r" \vee ".join(lit(k) for k in cl), pos="center", size="small")
        c.label((x, y + 0.62), rf"\mathtt{{{''.join(map(str, LETTER[i]))}}}", pos="center", size="small", color="accent")
    for k, (x, y) in low.items():
        c.circle((x, y), 0.34, width=0.9, fill="white")
        c.label((x, y), rf"x_{k}", pos="center", size="small")
        c.label((x, y - 0.68), rf"\mathtt{{{VALUE[k]}{{*}}{{*}}}}", pos="center", size="small", color="accent")
    c.view(0.0, 14.0, -0.4, 3.95)
