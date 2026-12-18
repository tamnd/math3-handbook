"""F7, Chapter 1, fig:ulc-strategies. Normal order and applicative order on two terms.

Left, the reduction graph of (λx.xx)((λy.y)z) again, with the path of normal order (contract the leftmost redex) and
the path of applicative order (contract the leftmost of the innermost redexes). Right, the graph of (λx.y)Ω: normal
order reaches y in one step, while applicative order contracts Ω to itself for ever. The program computes the paths
with f7kit.reduce, as the Go function Reduce does, and checks them against the traces of ExampleReduce and
ExampleReduce_strategies: 3 steps and 2 steps to zz on the left, 1 step to y and no normal form on the right.
"""

from f7kit import abbreviate, edge, graph, key, loop, parse, reduce, show, term_node

from mhb.figlib import FULL, figure

M = parse("(λx.xx)((λy.y)z)")
NODES, EDGES = graph(M)
TEXT = [show(n) for n in NODES]
INDEX = {key(n): i for i, n in enumerate(NODES)}
NO, ok1 = reduce("normal", M, 20)
AO, ok2 = reduce("applicative", M, 20)
NO_PATH = [INDEX[key(n)] for n in NO]
AO_PATH = [INDEX[key(n)] for n in AO]
assert ok1 and ok2 and NO_PATH == [0, 1, 3, 5] and AO_PATH == [0, 2, 5]

W = parse("(λx.y)Ω")
WN, WE = graph(W)
WT = [abbreviate(show(n)) for n in WN]
assert WT == ["(λx.y)Ω", "y"] and WE == [(0, 1), (0, 0)]
WNO, ok3 = reduce("normal", W, 20)
WAO, ok4 = reduce("applicative", W, 3)
assert ok3 and [abbreviate(show(n)) for n in WNO] == ["(λx.y)Ω", "y"]
assert not ok4 and len(WAO) == 4 and all(key(n) == key(W) for n in WAO)

H = 2.2
PLACE = {0: (1.9, 1.85), 1: (1.0, 1.3), 2: (3.0, 1.3), 3: (0.55, 0.75), 4: (1.65, 0.75), 5: (1.9, 0.2)}
RIGHT = {0: (4.45, 1.3), 1: (4.45, 0.2)}
ALT = ("Two reduction graphs. Left, the six terms of (λx.xx)((λy.y)z) with their seven arrows. The three arrows of "
       "normal order, through (λy.y)z((λy.y)z) and z((λy.y)z) to zz, are in one colour; the two arrows of applicative "
       "order, through (λx.xx)z to zz, are dashed in a second colour. Right, (λx.y)Ω with a loop back to itself, "
       "dashed in the second colour, and an arrow down to y in the first colour.")


@figure("f7-ulc-strategies", size=(FULL, H), alt=ALT)
def strategies(c):
    c.view(0, FULL, 0, H)
    no = set(zip(NO_PATH, NO_PATH[1:]))
    ao = set(zip(AO_PATH, AO_PATH[1:]))
    for i, p in PLACE.items():
        term_node(c, p, TEXT[i])
    for a, b in EDGES:
        if (a, b) in no:
            edge(c, PLACE[a], TEXT[a], PLACE[b], TEXT[b], color="series1", width=0.9)
        elif (a, b) in ao:
            edge(c, PLACE[a], TEXT[a], PLACE[b], TEXT[b], color="series2", width=0.9, dash="dashed")
        else:
            edge(c, PLACE[a], TEXT[a], PLACE[b], TEXT[b], color="muted", width=0.5)
    for i, p in RIGHT.items():
        term_node(c, p, WT[i])
    edge(c, RIGHT[0], WT[0], RIGHT[1], WT[1], color="series1", width=0.9)
    loop(c, RIGHT[0], WT[0], color="series2", width=0.9, dash="dashed")
    c.text((0.05, 2.1), "normal order", pos="right", color="series1", size="small")
    c.text((0.05, 1.93), "applicative order", pos="right", color="series2", size="small")
