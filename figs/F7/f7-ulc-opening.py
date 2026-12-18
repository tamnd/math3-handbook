"""F7, Chapter 1, fig:ulc-opening. The reduction graph of (λx.xx)((λy.y)z).

Each box is a term that the opening term reaches, and each arrow is one β-step. The program finds the graph with
f7kit.graph, a search in breadth that the Go function ReductionGraph mirrors, and checks the six terms and seven edges
that the Go test ExampleReductionGraph prints. It also checks that zz is the one term with no step out, and that every
path from the top ends there.
"""

from f7kit import graph, parse, redexes, show

from mhb.figlib import FULL, figure
from f7kit import edge, term_node

NODES, EDGES = graph(parse("(λx.xx)((λy.y)z)"))
TEXT = [show(n) for n in NODES]
assert TEXT == ["(λx.xx)((λy.y)z)", "(λy.y)z((λy.y)z)", "(λx.xx)z", "z((λy.y)z)", "(λy.y)zz", "zz"]
assert EDGES == [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (3, 5), (4, 5)]
assert [i for i, n in enumerate(NODES) if not redexes(n)] == [5]
assert all(any(a == i for a, _ in EDGES) for i in range(5))   # every other term has a step out

H = 2.0
PLACE = {0: (2.65, 1.8), 1: (1.3, 1.25), 2: (4.0, 1.25), 3: (0.55, 0.7), 4: (2.05, 0.7), 5: (2.65, 0.15)}
ALT = ("A graph of six terms in boxes joined by arrows. At the top is (λx.xx)((λy.y)z). One arrow goes down left to "
       "(λy.y)z((λy.y)z) and one down right to (λx.xx)z. From (λy.y)z((λy.y)z) two arrows go down to z((λy.y)z) and "
       "to (λy.y)zz. The three terms z((λy.y)z), (λy.y)zz and (λx.xx)z each have one arrow to zz at the bottom.")


@figure("f7-ulc-opening", size=(FULL, H), alt=ALT)
def opening(c):
    c.view(0, FULL, 0, H)
    for i, p in PLACE.items():
        term_node(c, p, TEXT[i], color="accent" if i == 5 else "ink")
    for a, b in EDGES:
        edge(c, PLACE[a], TEXT[a], PLACE[b], TEXT[b], width=0.6)
