"""F10, Chapter 6, fig:intl-mono-epi. A mono and an epi of finite sets, with their formulas.

Left: f from X = {1, 2, 3} to Y = {a, b, c, d} with f(1) = a, f(2) = c, f(3) = d. Right: g from X = {1, 2, 3, 4}
to Y = {a, b, c} with g(1) = a, g(2) = a, g(3) = b, g(4) = c. The program checks the formula of the mono for f and
the formula of the epi for g, and that f is not an epi and g is not a mono.
"""

from mhb.figlib import FULL, figure

F = {1: "a", 2: "c", 3: "d"}
G = {1: "a", 2: "a", 3: "b", 4: "c"}
FY, GY = ["a", "b", "c", "d"], ["a", "b", "c"]
assert all(F[x] != F[z] for x in F for z in F if x != z)            # f(x) = f(x') implies x = x'
assert all(any(G[x] == y for x in G) for y in GY)                   # for all y there is x with g(x) = y
assert set(F.values()) != set(FY) and len(set(G.values())) < len(G)

ALT = ("Two panels. In the first, three dots 1, 2, 3 on the left and four dots a, b, c, d on the right, with arrows "
       "1 to a, 2 to c, 3 to d; no two arrows meet. Its caption is the formula f of x equals f of x prime implies x "
       "equals x prime. In the second, four dots 1 to 4 on the left and three dots a, b, c on the right, with "
       "arrows 1 and 2 to a, 3 to b, 4 to c; each right dot is hit. Its caption is the formula for all y there is x "
       "with f of x equal to y.")


def draw(c, m, xs, ys, name):
    c.view(-0.8, 2.8, -0.5, 3.6)
    px = {x: (0.0, 3.0 - (3.0 / max(len(xs) - 1, 1)) * i) for i, x in enumerate(xs)}
    py = {y: (2.0, 3.0 - (3.0 / max(len(ys) - 1, 1)) * i) for i, y in enumerate(ys)}
    for x, p in px.items():
        c.point(p, label=str(x), pos="left")
    for y, p in py.items():
        c.point(p, label=y, pos="right", color="accent" if y in m.values() else "ink")
    for x, y in m.items():
        c.arrow((px[x][0] + 0.12, px[x][1]), (py[y][0] - 0.12, py[y][1]), width=0.6)
    c.label((1.0, 3.35), name, pos="center")


@figure("f10-intl-mono-epi", size=(FULL * 0.9, 2.2), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def mono_epi(a, b):
    draw(a, F, [1, 2, 3], FY, "X \\to Y")
    a.caption = "a mono: $f(x) = f(x') \\Rightarrow x = x'$"
    draw(b, G, [1, 2, 3, 4], GY, "X \\to Y")
    b.caption = "an epi: $\\forall y \\, \\exists x \\, f(x) = y$"
