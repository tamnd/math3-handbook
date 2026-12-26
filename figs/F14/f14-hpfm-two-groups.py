"""F14, Chapter 4, fig:hpfm-two-groups. The groups Z/4 and Z/2 x Z/2 inside the algebra C^4.

The program computes all products in each coordinate, and checks that each set of four vectors is a basis of C^4 and
closed under the product.
"""

from mhb.figlib import FULL, figure

ONE = (1, 1, 1, 1)
times = lambda u, v: tuple(s * t for s, t in zip(u, v))
g, p, q = (1, 1j, -1, -1j), (1, -1, 1, -1), (1, 1, -1, -1)
CYCLIC = [("1", ONE), ("g", g), ("g^2", times(g, g)), ("g^3", times(g, times(g, g)))]
KLEIN = [("1", ONE), ("a", p), ("b", q), ("ab", times(p, q))]


def table(group):
    """The names in the multiplication table; a product outside the set is an error."""
    names = {v: n for n, v in group}
    return [[names[times(u, v)] for _, v in group] for _, u in group]


for group in (CYCLIC, KLEIN):                          # four orthogonal vectors are a basis
    for i, (_, u) in enumerate(group):
        for j, (_, v) in enumerate(group):
            assert sum(s * complex(t).conjugate() for s, t in zip(u, v)) == (4 if i == j else 0)
assert table(CYCLIC)[1] == ["g", "g^2", "g^3", "1"] and [table(KLEIN)[i][i] for i in range(4)] == ["1"] * 4

ALT = ("Two multiplication tables with four rows and four columns, and under each table its four vectors. Left: 1, g, "
       "g^2, g^3 with g = (1, i, -1, -i), g^2 = (1, -1, 1, -1) and g^3 = (1, -i, -1, i); each row is the row above it "
       "moved by one place. Right: 1, a, b, ab with a = (1, -1, 1, -1), b = (1, 1, -1, -1) and ab = (1, -1, -1, 1); the "
       "diagonal has only the element 1.")
TINT = (0.94, 0.78, 0.6, 0.4)
number = {1: "1", -1: "-1", 1j: "i", -1j: "-i"}


@figure("f14-hpfm-two-groups", size=(FULL, 2.9), alt=ALT)
def two_groups(a):
    def draw(x0, group):
        t = table(group)
        order = [n for n, _ in group]
        w, h = 1.0, 0.72
        for i, n in enumerate(order):
            a.label((x0 + (i + 0.5) * w, 4 * h + 0.32), n, pos="center", size="small")
            a.label((x0 - 0.4, (3.5 - i) * h), n, pos="center", size="small")
            for j in range(4):
                x, y = x0 + j * w, (3 - i) * h
                box = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
                a.region(box, color="accent", k=TINT[order.index(t[i][j])])
                a.polygon(box, color="muted", width=0.4)
                a.label((x + w / 2, y + h / 2), t[i][j], pos="center", size="small")
        for i, (n, v) in enumerate(group):
            a.label((x0 + 2 * w, -0.5 - 0.5 * i), f"{n} = ({', '.join(number[z] for z in v)})", pos="center",
                    size="small")

    draw(0.0, CYCLIC)
    draw(6.0, KLEIN)
