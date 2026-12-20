"""F7, Chapter 6, fig:girsn-conditions. The condition CR3 on two reduction graphs.

Left, the reduction graph of M = (λx.x y)((λz.z) w): a diamond of four neutral terms. CR3 puts them in every
candidate from the bottom up, in the order of ν: first the normal term w y, which has no reduct, then the two terms
of ν = 1, then M. Right, the graph of (λx.x)(λy.y): its only reduct is the abstraction λy.y, which is not neutral, so
CR3 forces nothing, and the least candidate N0 contains neither term. The program computes both graphs with f7kit,
ν of each term, and the least set that CR3 forces, by the rule of the function Least of the chapter.
"""

from f7kit import edge, graph, half_width, parse, show, term_node

from mhb.figlib import FULL, figure


def analyse(src):
    nodes, edges = graph(parse(src))
    nu = [0] * len(nodes)
    for _ in nodes:   # ν by repeated relaxation over the finite acyclic graph
        for i, j in edges:
            nu[i] = max(nu[i], nu[j] + 1)
    forced = [False] * len(nodes)
    for v in range(max(nu) + 1):
        for i, n in enumerate(nodes):
            if nu[i] == v:
                forced[i] = n[0] != "lam" and all(forced[j] for a, j in edges if a == i)
    return [show(n) for n in nodes], edges, nu, forced


LEFT = analyse("(λx.xy)((λz.z)w)")
RIGHT = analyse("(λx.x)(λy.y)")
assert LEFT[0] == ["(λx.xy)((λz.z)w)", "(λz.z)wy", "(λx.xy)w", "wy"]
assert LEFT[2] == [2, 1, 1, 0] and all(LEFT[3])
assert RIGHT[0] == ["(λx.x)(λy.y)", "λy.y"] and RIGHT[2] == [1, 0] and not any(RIGHT[3])
PRINT = {"(λx.xy)((λz.z)w)": "(λx.x y)((λz.z) w)", "(λz.z)wy": "(λz.z) w y", "(λx.xy)w": "(λx.x y) w",
         "wy": "w y", "(λx.x)(λy.y)": "(λx.x)(λy.y)", "λy.y": "λy.y"}
H = 1.95
ALT = ("Two reduction graphs. Left, a diamond: the term lambda x dot x y applied to (lambda z dot z) w at the top, "
       "two reducts in the middle, and w y at the bottom, with nu = 2, 1, 1 and 0. Numbers 1 to 4 give the order in "
       "which CR3 puts the four neutral terms in every candidate, from the bottom up. Right, lambda x dot x applied "
       "to lambda y dot y, with one step to the abstraction lambda y dot y, marked not neutral; neither term is "
       "forced.")


@figure("f7-girsn-conditions", size=(FULL, H), alt=ALT)
def conditions(c):
    c.view(0, FULL, 0, H)
    names, edges, nu, forced = LEFT
    xm = 1.55
    pos = [(xm, H - 0.25), (xm - 0.85, H / 2 - 0.05), (xm + 0.85, H / 2 - 0.05), (xm, 0.35)]
    order = sorted(range(len(names)), key=lambda i: (nu[i], i))
    for i, j in edges:
        edge(c, pos[i], PRINT[names[i]], pos[j], PRINT[names[j]], width=0.6)
    for k, i in enumerate(order):
        term_node(c, pos[i], PRINT[names[i]], color="series1" if forced[i] else "ink")
        c.circle((pos[i][0] - half_width(PRINT[names[i]]) - 0.15, pos[i][1]), 0.075, color="series1", width=0.5)
        c.text((pos[i][0] - half_width(PRINT[names[i]]) - 0.15, pos[i][1]), f"{k + 1}", pos="center",
               size="scriptsize", color="series1")
        c.label((pos[i][0], pos[i][1] - 0.24), rf"\nu = {nu[i]}", pos="center", size="scriptsize", color="muted")
    names, edges, nu, forced = RIGHT
    xr = 4.35
    pos = [(xr, H - 0.25), (xr, 0.35)]
    for i, j in edges:
        edge(c, pos[i], PRINT[names[i]], pos[j], PRINT[names[j]], width=0.6)
    for i in range(len(names)):
        term_node(c, pos[i], PRINT[names[i]])
    c.text((xr + 0.35, 0.35), "not neutral", pos="right", size="scriptsize", color="muted")
    c.text((xr + 0.12, H / 2), "nothing forced", pos="right", size="scriptsize", color="muted")
