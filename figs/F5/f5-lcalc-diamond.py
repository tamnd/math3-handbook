"""F5, Chapter 5, fig:lcalc-diamond. The proof of the Church-Rosser theorem by parallel reduction.

Left: one β-step does not close a diamond with one step on each side: from M = (λx. x x)((λy. y) z) the outer step
copies the inner redex, and needs two steps to reach z z, where the inner step needs one. Middle: the triangle
property of the complete development, M ⇒ N implies N ⇒ M*. Right: the diamonds of ⇒ tile the rectangle spanned by
two reductions. The program computes the parallel reducts and the complete development of M (f5kit, after
examples/F5/lambda) and checks that every parallel reduct of M reaches M* = z z in one parallel step.
"""

from f5kit import l_app, l_inst, l_lam, l_parse, l_str

from mhb.figlib import FULL, figure


def par(t):
    """All the terms N with t ⇒ N, by the four rules of parallel reduction."""
    if t[0] in "vf":
        return {t}
    if t[0] == "l":
        return {l_lam(t[1], b) for b in par(t[2])}
    out = {l_app(f, a) for f in par(t[1]) for a in par(t[2])}
    if t[1][0] == "l":
        out |= {l_inst(b, 0, a) for b in par(t[1][2]) for a in par(t[2])}
    return out


def dev(t):
    """The complete development t*."""
    if t[0] in "vf":
        return t
    if t[0] == "l":
        return l_lam(t[1], dev(t[2]))
    if t[1][0] == "l":
        return l_inst(dev(t[1][2]), 0, dev(t[2]))
    return l_app(dev(t[1]), dev(t[2]))


M = l_parse("(λx. x x) ((λy. y) z)")
MS = dev(M)
assert l_str(MS) == "z z"
P = par(M)
assert {l_str(n) for n in P} == {"(λx. x x) ((λy. y) z)", "(λy. y) z ((λy. y) z)", "(λx. x x) z", "z z"}
assert all(MS in par(n) for n in P)

ALT = ("Three panels. Left: a diamond whose top is the term M, with one step to the left to the term with the argument "
       "copied, and one step to the right to (lambda x. x x) z; the left side needs two steps down to z z and the "
       "right side one. Middle: a triangle, M with a parallel step to N, and both M and N with parallel steps to M "
       "star. Right: a grid of small diamonds between two reductions from M, along the top and the left edge, "
       "filled row by row to the far corner P.")


@figure("f5-lcalc-diamond", size=(FULL, 2.0), alt=ALT)
def diamond(c):
    c.view(-0.2, 11.0, -3.1, 0.3)
    # left: one step does not close the diamond
    pts = {"M": (2.0, 0.0), "L": (0.8, -1.1), "R": (3.2, -1.1), "L2": (0.8, -2.0), "P": (2.0, -2.9)}
    tx = {"M": r"M = (\lambda x.\,x\,x)\,((\lambda y.\,y)\,z)", "L": r"(\lambda y.\,y)\,z\,((\lambda y.\,y)\,z)", "R": r"(\lambda x.\,x\,x)\,z",
          "L2": r"z\,((\lambda y.\,y)\,z)", "P": r"z\,z"}
    for k, (x, y) in pts.items():
        c.label((x, y), tx[k], pos="center", size="scriptsize")
    for a, b in [("M", "L"), ("M", "R"), ("L", "L2"), ("L2", "P"), ("R", "P")]:
        (xa, ya), (xb, yb) = pts[a], pts[b]
        c.arrow((xa + 0.15 * (xb - xa), ya - 0.18), (xb - 0.15 * (xb - xa), yb + 0.18), width=0.6)
    c.path([(4.3, 0.3), (4.3, -3.1)], color="light", width=0.4)
    # middle: the triangle
    c.label((5.0, -0.3), "M", pos="center", size="footnotesize")
    c.label((7.0, -0.3), "N", pos="center", size="footnotesize")
    c.label((6.0, -2.3), "M^*", pos="center", size="footnotesize")
    for (p, q) in [((5.25, -0.3), (6.75, -0.3)), ((5.15, -0.5), (5.85, -2.1)), ((6.85, -0.5), (6.15, -2.1))]:
        c.arrow(p, q, color="accent", width=0.7)
    c.label((6.0, -0.3), r"\Rightarrow", pos="above", size="scriptsize", color="accent")
    c.label((5.5, -1.3), r"\Rightarrow", pos="left", size="scriptsize", color="accent")
    c.label((6.5, -1.3), r"\Rightarrow", pos="right", size="scriptsize", color="accent")
    c.path([(7.7, 0.3), (7.7, -3.1)], color="light", width=0.4)
    # right: tiling
    x0, y0, w, h = 8.2, -0.2, 0.75, 0.85
    for i in range(4):
        for j in range(4):
            x, y = x0 + w * j, y0 - h * i
            if j < 3:
                c.arrow((x + 0.08, y), (x + w - 0.08, y), color="accent" if i == 0 else "muted", width=0.5)
            if i < 3:
                c.arrow((x, y - 0.08), (x, y - h + 0.08), color="accent" if j == 0 else "muted", width=0.5)
            c.point((x, y), r=1.1, color="ink")
    c.label((x0, y0), "M", pos="above left", size="scriptsize")
    c.label((x0 + 3 * w, y0), "N_1", pos="above", size="scriptsize")
    c.label((x0, y0 - 3 * h), "N_2", pos="left", size="scriptsize")
    c.label((x0 + 3 * w, y0 - 3 * h), "P", pos="below right", size="scriptsize")
