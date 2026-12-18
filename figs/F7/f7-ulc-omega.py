"""F7, Chapter 1, fig:ulc-omega. Three reduction graphs with a loop.

Left, Ω = (λx.xx)(λx.xx) reduces to itself and to nothing else, so it has no normal form. Middle, (λx.y)Ω has the normal
form y but also an infinite path round its loop: it is weakly normalizing and not strongly normalizing. Right, KIΩ
reaches λx.x in two steps by normal order and has loops at the first two terms. The program finds the graphs with
f7kit.graph and checks them against ExampleReduce_omega: 1, 2 and 3 nodes with the edges listed there.
"""

from f7kit import abbreviate, edge, graph, loop, parse, redexes, show, term_node

from mhb.figlib import FULL, figure

GRAPHS = []
for src, nodes, edges in [("Ω", ["Ω"], [(0, 0)]),
                          ("(λx.y)Ω", ["(λx.y)Ω", "y"], [(0, 1), (0, 0)]),
                          ("KIΩ", ["(λx.λy.x)(λx.x)Ω", "(λy.λx.x)Ω", "λx.x"], [(0, 1), (0, 0), (1, 2), (1, 1)])]:
    ns, es = graph(parse(src))
    text = [abbreviate(show(n)) for n in ns]
    assert text == nodes and es == edges, (text, es)
    assert sum(1 for n in ns if not redexes(n)) == (0 if src == "Ω" else 1)
    GRAPHS.append((text, es))

H = 1.75
PLACES = [[(0.55, 1.0)], [(2.05, 1.3), (2.05, 0.3)], [(4.05, 1.55), (4.05, 0.95), (4.05, 0.35)]]
ALT = ("Three graphs. Left, the term Ω in a box with a loop arrow back to itself. Middle, (λx.y)Ω with a loop back "
       "to itself and an arrow down to y. Right, (λx.λy.x)(λx.x)Ω with a loop and an arrow down to (λy.λx.x)Ω, which "
       "has a loop and an arrow down to λx.x.")


@figure("f7-ulc-omega", size=(FULL, H), alt=ALT)
def omega(c):
    c.view(0, FULL, 0, H)
    for (text, es), places in zip(GRAPHS, PLACES):
        for i, p in enumerate(places):
            term_node(c, p, text[i], color="ink" if any(a == i for a, _ in es) else "series1")
        for a, b in es:
            if a == b:
                loop(c, places[a], text[a], color="series2", width=0.6)
            else:
                edge(c, places[a], text[a], places[b], text[b], width=0.6)
