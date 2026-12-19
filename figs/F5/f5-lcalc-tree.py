"""F5, Chapter 5, fig:lcalc-tree. Two λ-terms as trees, with binding arcs and de Bruijn indices.

Left, c_2 = λf x. f (f x); right, (λx. x x)(λy. y). A node @ is an application, a node λx an abstraction, and a dashed
arc joins each bound leaf to its λ, with the de Bruijn index under the leaf: the number of λ nodes between the leaf
and its binder. The program parses both terms (f5kit, after examples/F5/lambda), lays out the trees and checks the
indices against the parsed terms.
"""

from f5kit import l_layout, l_numeral, l_parse, l_str

from mhb.figlib import FULL, figure

C2 = l_numeral(2)
T2 = l_parse("(λx. x x) (λy. y)")
assert l_str(C2) == "λf x. f (f x)" and l_str(T2) == "(λx. x x) (λy. y)"


def indices(t, out=None):
    out = [] if out is None else out
    if t[0] == "v":
        out.append(t[1])
    elif t[0] == "l":
        indices(t[2], out)
    elif t[0] == "a":
        indices(t[1], out)
        indices(t[2], out)
    return out


assert indices(C2) == [1, 1, 0] and indices(T2) == [0, 0, 0]

ALT = ("Two trees. Left: the numeral two, a node lambda f above a node lambda x above an application node whose "
       "children are the leaf f and another application of f to x. Dashed arcs join the two leaves f to lambda f "
       "and the leaf x to lambda x; the indices under the leaves are 1, 1 and 0. Right: an application node with "
       "the trees of lambda x. x x and lambda y. y; each leaf has index 0.")


def draw(c, t, x0, dx, dy, bulge=None):
    nodes, edges, binds = l_layout(t, dx, dy)
    P = [(x0 + x, y) for x, y, _, _ in nodes]
    for i, j in edges:
        c.segment(P[i], P[j], color="muted", width=0.5)
    for b, (i, j) in enumerate(binds):
        (xa, ya), (xb, yb) = P[i], P[j]
        side = -1 if xa < xb - 1e-9 else 1
        mx, my = (xa + xb) / 2 + side * (bulge or {}).get(b, 0.25 + 0.3 * abs(ya - yb)), (ya + yb) / 2
        pts = []
        for k in range(21):
            s = k / 20
            pts.append(((1 - s) ** 2 * xa + 2 * s * (1 - s) * mx + s * s * xb,
                        (1 - s) ** 2 * ya + 2 * s * (1 - s) * my + s * s * yb))
        c.path(pts, color="accent", width=0.5, dash="dashed")
    for (x, y), (_, _, kind, text) in zip(P, nodes):
        c.point((x, y), r=1.2, color="ink")
        c.label((x, y), text, pos="left" if kind != "v" else "below", size="footnotesize",
                color="accent" if kind == "l" else "ink")
    k = 0
    vals = indices(t)
    for (x, y), (_, _, kind, _) in zip(P, nodes):
        if kind == "v":
            c.label((x, y - 0.3), str(vals[k]), pos="below", size="scriptsize", color="muted")
            k += 1
    return P


@figure("f5-lcalc-tree", size=(FULL, 2.4), alt=ALT)
def tree(c):
    c.view(-0.6, 8.6, -4.6, 0.6)
    P = draw(c, C2, 0.6, 1.0, 1.0, bulge={1: 0.3})    # the inner f: between the two @ labels
    c.label(P[0], "c_2", pos="above", size="footnotesize", color="accent", gap=4)
    draw(c, T2, 5.0, 1.0, 1.0)
