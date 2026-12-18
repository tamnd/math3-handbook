"""F7, Chapter 1, fig:ulc-de-bruijn. Two α-equivalent terms and their common term with de Bruijn indices.

Left and right, the trees of λx.x(λy.yx)z and λu.u(λv.vu)z with their bindings. Middle, the tree of both with indices:
a λ carries no name, and a bound occurrence carries the number of λ nodes on the path between it and its binder; the
free z keeps its name. The program counts the λ nodes on each path, checks that the count is the index that f7kit.to_index
gives (the Go function ToIndex), and checks that both terms print as λ.0 (λ.0 1) z, as in ExampleToIndex.
"""

from f7kit import binders, draw_tree, named_at, parse_named, show_index, to_index

from mhb.figlib import FULL, figure

LEFT = parse_named("λx.x(λy.yx)z")
RIGHT = parse_named("λu.u(λv.vu)z")
assert show_index(to_index(LEFT)) == show_index(to_index(RIGHT)) == "λ.0 (λ.0 1) z"
B = binders(LEFT)


def index_of(path):
    """The number of λ nodes strictly between the occurrence at path and its binder."""
    b = B[path]
    return path[len(b) + 1:].count("b")


def at_index(m, path):
    for ch in path:
        m = m[1] if ch in "fb" else m[2]
    return m


IX = to_index(LEFT)
for p, b in B.items():
    if b is not None:
        assert at_index(IX, p) == ("var", index_of(p), named_at(LEFT, p)[1])
assert sorted(index_of(p) for p, b in B.items() if b is not None) == [0, 0, 1]


def index_text(path, t):
    if t[0] == "lam":
        return r"\lambda"
    if t[0] == "var" and B[path] is not None:
        return str(index_of(path))
    return "@" if t[0] == "app" else t[1]


H = 2.15
ALT = ("Three trees side by side, each with the same shape: λ, then @, then on the left @ with a variable and a λ "
       "over an @ of two variables, and on the right z. The left tree has the names x and y, the right tree the names "
       "u and v. The middle tree has bare λ nodes and the numbers 0, 0 and 1 at the bound occurrences, with z kept. "
       "Dashed arcs join each bound occurrence to its λ. Arrows go from the left and right trees to the middle one. "
       "Below the middle tree is the line λ.0 (λ.0 1) z.")


@figure("f7-ulc-de-bruijn", size=(FULL, H), alt=ALT)
def de_bruijn(c):
    c.view(0, FULL, 0, H)
    top = 1.95
    # leaves 0.29 apart; the arc from the inner bound variable goes round the free z on the right
    for x0, m in [(0.29, LEFT), (4.14, RIGHT)]:
        draw_tree(c, m, (x0, top), dx=0.29, dy=0.34, bulge=0.14)
    draw_tree(c, LEFT, (2.215, top), dx=0.29, dy=0.34, text=index_text, bulge=0.14)
    c.arrow((1.5, top - 0.5), (1.88, top - 0.5), color="muted", width=0.6)
    c.arrow((3.8, top - 0.5), (3.42, top - 0.5), color="muted", width=0.6)
    c.label((2.759, 0.07), r"\lambda.\,0\ (\lambda.\,0\ 1)\ z", pos="center", color="series1")
