"""F5, Chapter 5, fig:lcalc-ski. Combinators in place of bound variables.

Left: S K K x reaches x in two weak steps, so S K K acts as the identity I. Right: the tree of the translation of
c_2 = λf x. f (f x) into S and K by bracket abstraction, with 24 leaves; each inner node is an application. The
program translates the numeral (f5kit, after examples/F5/lambda/ski.go), checks the sizes given in the text and the
21 weak steps from the translation applied to f and x to f (f x).
"""

from f5kit import (CL_K, CL_S, cl_app, cl_normalize, cl_size, cl_step, cl_str, l_numeral, l_std, l_to_cl)

from mhb.figlib import FULL, figure

X, F = ("v", "x"), ("v", "f")
I3 = cl_app(CL_S, CL_K, CL_K, X)
TRACE = [I3]
while (n := cl_step(TRACE[-1])) is not None:
    TRACE.append(n)
assert [cl_str(c) for c in TRACE] == ["S K K x", "K x (K x)", "x"]

C2 = l_to_cl(l_numeral(2))
SIZES = {"I": 3, "K": 6, "S": 39, "c_0": 4, "c_1": 14, "c_2": 24, "succ": 45}
TERMS = {"I": l_std("λx. x"), "K": l_std("λx y. x"), "S": l_std("λx y z. x z (y z)"), "c_0": l_numeral(0),
         "c_1": l_numeral(1), "c_2": l_numeral(2), "succ": l_std("λn f x. f (n f x)")}
assert {k: cl_size(l_to_cl(t)) for k, t in TERMS.items()} == SIZES
NF, STEPS = cl_normalize(cl_app(C2, F, X))
assert NF == cl_app(F, cl_app(F, X)) and STEPS == 21


def layout(c):
    nodes, edges, leaf = [], [], [0]

    def go(c, d):
        i = len(nodes)
        nodes.append(None)
        if c[0] != "@":
            nodes[i] = (leaf[0], -d, c[0])
            leaf[0] += 1
            return i
        j, k = go(c[1], d + 1), go(c[2], d + 1)
        edges.extend([(i, j), (i, k)])
        nodes[i] = ((nodes[j][0] + nodes[k][0]) / 2, -d, "@")
        return i

    go(c, 0)
    return nodes, edges


NODES, EDGES = layout(C2)
assert sum(1 for n in NODES if n[2] != "@") == 24
DEPTH = -min(n[1] for n in NODES)

ALT = ("Two panels. Left: three lines, S K K x, then K x (K x) by the rule for S, then x by the rule for K. Right: a "
       "binary tree with 24 leaves, each leaf the letter S or K, each inner node an application; it is the "
       "translation of the Church numeral two, and the note under it says that applied to f and x it reaches "
       "f (f x) in 21 weak steps.")


@figure("f5-lcalc-ski", size=(FULL, 2.3), alt=ALT)
def ski(c):
    c.view(-0.2, 12.2, -4.1, 0.4)
    tex = [r"\mathsf{S}\,\mathsf{K}\,\mathsf{K}\,x", r"\mathsf{K}\,x\,(\mathsf{K}\,x)", r"x"]
    rule = [r"\mathsf{S}", r"\mathsf{K}"]
    for k, s in enumerate(tex):
        y = -0.4 - 1.3 * k
        c.label((1.4, y), s, pos="center", size="footnotesize")
        if k < 2:
            c.arrow((1.4, y - 0.3), (1.4, y - 1.0), width=0.6)
            c.label((1.5, y - 0.65), rule[k], pos="right", size="scriptsize", color="accent")
    c.path([(3.2, 0.4), (3.2, -4.1)], color="light", width=0.4)
    dx, dy, x0 = 8.0 / 23, 3.0 / DEPTH, 3.8
    P = [(x0 + dx * x, dy * y) for x, y, _ in NODES]
    for i, j in EDGES:
        c.segment(P[i], P[j], color="muted", width=0.5)
    for (x, y), (_, _, kind) in zip(P, NODES):
        if kind == "@":
            c.point((x, y), r=1.0, color="ink")
        else:
            c.label((x, y), r"\mathsf{" + kind + "}", pos="below", size="scriptsize",
                    color="accent" if kind == "S" else "ink", gap=1)
    c.label(P[0], "c_2", pos="above", size="footnotesize", color="accent", gap=3)
    c.label((x0 + 4.0, -3.85), r"c_2\, f\, x \text{ reaches } f\,(f\,x) \text{ in } 21 \text{ weak steps}",
            pos="center", size="scriptsize", color="muted")
