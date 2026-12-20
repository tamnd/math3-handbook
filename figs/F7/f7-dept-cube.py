"""F7, Chapter 7, fig:dept-cube. Barendregt's λ-cube: eight pure type systems at the corners of a cube.

Each corner has the rule (*, *) and some of the three others. Going up adds (□, *), terms that depend on types
(polymorphism); going right adds (*, □), types that depend on terms (dependent types); going back adds (□, □), types
that depend on types (type operators). The program builds the corners from the three bits, names them as Corner in
examples/F7/dept/pts.go does, checks that each edge adds one rule, and that λ→ and λC are the bottom and the top.
"""

from itertools import product

from mhb.figlib import FULL, figure

NAME = {(0, 0, 0): r"\lambda{\to}", (1, 0, 0): r"\lambda 2", (0, 0, 1): r"\lambda\underline{\omega}",
        (1, 0, 1): r"\lambda\omega", (0, 1, 0): r"\lambda P", (1, 1, 0): r"\lambda P2",
        (0, 1, 1): r"\lambda P\underline{\omega}", (1, 1, 1): r"\lambda C"}
RULE = [r"(\mdlgwhtsquare, *)", r"(*, \mdlgwhtsquare)", r"(\mdlgwhtsquare, \mdlgwhtsquare)"]  # poly, dep, oper
WHAT = ["terms on types", "types on terms", "types on types"]


def rules(v):
    return {"(*,*)"} | {r for r, b in zip(["(□,*)", "(*,□)", "(□,□)"], v) if b}


CORNERS = list(product((0, 1), repeat=3))
EDGES = [(u, v) for u in CORNERS for v in CORNERS if sum(b - a for a, b in zip(u, v)) == 1 and all(b >= a for a, b in zip(u, v))]
assert len(EDGES) == 12 and all(len(rules(v) - rules(u)) == 1 and rules(u) < rules(v) for u, v in EDGES)
assert len(set(NAME.values())) == 8 and rules((0, 0, 0)) == {"(*,*)"} and len(rules((1, 1, 1))) == 4
H = 2.3
X0, Y0 = 1.85, 0.3


def pos(v):
    poly, dep, oper = v
    return (X0 + 2.2 * dep + 0.95 * oper, Y0 + 1.25 * poly + 0.6 * oper)


ALT = ("A cube drawn in oblique view with a system at each corner. Front bottom left is lambda arrow, front bottom right "
       "lambda P, front top left lambda 2, front top right lambda P2; at the back, bottom left lambda omega underlined, "
       "bottom right lambda P omega underlined, top left lambda omega, top right lambda C. Arrows along the edges go up, "
       "right and back. A key at the left says: up adds the rule (box, star), right adds (star, box), back adds (box, "
       "box).")


@figure("f7-dept-cube", size=(FULL, H), alt=ALT)
def cube(c):
    c.view(0, FULL, 0, H)
    cols = ["series1", "series2", "series3"]
    for u, v in EDGES:
        k = [b - a for a, b in zip(u, v)].index(1)
        p, q = pos(u), pos(v)
        d = ((q[0] - p[0]), (q[1] - p[1]))
        n = (d[0] ** 2 + d[1] ** 2) ** 0.5
        sh = 0.2 / n
        c.arrow((p[0] + d[0] * sh, p[1] + d[1] * sh), (q[0] - d[0] * sh, q[1] - d[1] * sh), color=cols[k], width=0.6)
    for v in CORNERS:
        c.label(pos(v), NAME[v], pos="center", size="footnotesize")
    kx, ky = 0.05, 0.4
    for k, (dx, dy) in enumerate([(0, 0.38), (0.38, 0), (0.26, 0.17)]):
        y = ky + 0.55 * (2 - k)
        c.arrow((kx, y), (kx + dx, y + dy), color=cols[k], width=0.6)
        c.label((kx + 0.45, y + 0.12), RULE[k], pos="right", size="scriptsize", color=cols[k], gap=0)
        c.text((kx + 0.45, y - 0.06), WHAT[k], pos="right", size="scriptsize", color="muted")
