"""F7, Chapter 1, fig:ulc-triangle. The triangle property of parallel reduction, and the diamond it gives.

Left, the triangle: when M ⇒ N, also N ⇒ M*, so every parallel reduct of M meets M* in one more parallel step. Right,
the opening term M = (λx.xx)((λy.y)z): it has four parallel reducts, itself among them, and each of them reaches
M* = zz in one parallel step. The program computes the parallel reducts with f7kit.parallel (the Go function Parallel)
and M* with f7kit.develop, and checks the count 4 of ExampleDevelop and that zz is a parallel reduct of each.
"""

from f7kit import develop, edge, key, parallel, parse, show, term_node

from mhb.figlib import FULL, figure

M = parse("(λx.xx)((λy.y)z)")
STAR = develop(M)
PR = list(parallel(M).values())
assert show(STAR) == "zz" and len(PR) == 4
assert all(key(STAR) in parallel(n) for n in PR)
OTHERS = sorted((n for n in PR if key(n) not in (key(M), key(STAR))), key=lambda n: -len(show(n)))
assert [show(n) for n in OTHERS] == ["(λy.y)z((λy.y)z)", "(λx.xx)z"]
# The same holds for the eight parallel reducts of the term of the development figure.
M2 = parse("(λx.x((λy.y)x))((λz.z)w)")
assert len(parallel(M2)) == 8 and all(key(develop(M2)) in parallel(n) for n in parallel(M2).values())

H = 1.75
ALT = ("Left, a triangle of three points: M at the top left, N at the top right and M star at the bottom. A double "
       "arrow goes from M to N, a dashed double arrow from N to M star, and a double arrow from M to M star. Right, "
       "(λx.xx)((λy.y)z) at the top, with arrows to (λy.y)z((λy.y)z), to (λx.xx)z and straight down to zz at the "
       "bottom, which is M star. Dashed arrows go from the two middle terms to zz.")


def double(c, p, q, **kw):
    """A parallel step ⇒ from p to q: an arrow with a second line beside it."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = (dx * dx + dy * dy) ** 0.5
    nx, ny = -dy / d * 0.018, dx / d * 0.018
    c.arrow((p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny), **kw)
    c.segment((p[0] - nx, p[1] - ny), (q[0] - nx - 0.06 * dx / d, q[1] - ny - 0.06 * dy / d),
              color=kw.get("color", "ink"), width=kw.get("width", 0.6), dash=kw.get("dash", "solid"))


@figure("f7-ulc-triangle", size=(FULL, H), alt=ALT)
def triangle(c):
    c.view(0, FULL, 0, H)
    P = {"M": (0.3, 1.45), "N": (1.6, 1.45), "M^*": (0.95, 0.35)}
    for name, p in P.items():
        c.label(p, name, pos="center", color="accent" if name == "M^*" else "ink")
    double(c, (0.45, 1.45), (1.45, 1.45), width=0.6)
    double(c, (0.38, 1.32), (0.87, 0.48), width=0.6)
    double(c, (1.52, 1.32), (1.03, 0.48), width=0.6, color="accent", dash="dashed")
    T = {0: (3.6, 1.5), 1: (2.75, 0.95), 2: (4.5, 0.95), 3: (3.6, 0.3)}
    S = [show(M), show(OTHERS[0]), show(OTHERS[1]), show(STAR)]
    for i, p in T.items():
        term_node(c, p, S[i], color="accent" if i == 3 else "ink")
    edge(c, T[0], S[0], T[1], S[1], width=0.6)
    edge(c, T[0], S[0], T[2], S[2], width=0.6)
    for i in (1, 2):
        edge(c, T[i], S[i], T[3], S[3], width=0.6, color="accent", dash="dashed")
    edge(c, T[0], S[0], T[3], S[3], width=0.6)
    c.label((T[3][0] + 0.45, T[3][1]), "= M^*", pos="center", color="accent")
