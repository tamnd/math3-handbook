"""F9, Chapter 5, fig:fnam-opening. The name sigma of the opening and its value for the two filters."""

from mhb.figlib import FULL, figure, tint

EMPTY = frozenset()
ONE = frozenset({(EMPTY, "1")})
SIGMA = frozenset({(EMPTY, "a"), (ONE, "b")})
FILTERS = {"a": {"1", "a"}, "b": {"1", "b"}}


def value(name, g):
    return frozenset(value(n, g) for n, p in name if p in g)


assert value(SIGMA, FILTERS["a"]) == {EMPTY}
assert value(SIGMA, FILTERS["b"]) == {frozenset({EMPTY})}

ALT = ("Left: a tree for the name sigma. An edge with the condition a goes from the top to the empty name. An edge with "
       "the condition b goes to a second name, and from there an edge with the condition 1 goes to the empty name. "
       "Two arrows lead to the right. For the filter G_a the value is the set with the element 0. For the filter G_b "
       "the value is the set with the element 1, and 1 has the element 0.")


@figure("f9-fnam-opening", size=(FULL * 0.95, 1.9), alt=ALT)
def opening(c):
    def node(x, y, s, on=False, w=0.42):
        c.rounded_rect(x - w, y - 0.22, x + w, y + 0.22, 0.08, color="accent" if on else "ink", width=0.8,
                       fill=tint("accent", 0.88) if on else "white")
        c.label((x, y), s, pos="center", size="footnotesize")

    def edge(p, q, s="", side="left", on=False):
        a, b = (p[0], p[1] - 0.22), (q[0], q[1] + 0.22)
        c.segment(a, b, color="accent" if on else "ink", width=0.8)
        if s:
            c.label(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), s, pos=side, size="footnotesize", color="accent", gap=5)

    edge((0, 3), (-1.1, 1.7), "a", "left")
    edge((0, 3), (1.1, 1.7), "b", "right")
    edge((1.1, 1.7), (1.1, 0.4), r"\mathbb{1}", "right")
    node(0, 3, r"\sigma")
    node(-1.1, 1.7, r"\emptyset")
    node(1.1, 1.7, r"\{(\emptyset, \mathbb{1})\}", w=0.85)
    node(1.1, 0.4, r"\emptyset")
    c.arrow((2.3, 2.6), (3.8, 2.6), color="muted", width=0.8)
    c.label((3.05, 2.6), "G_a", pos="above", size="footnotesize", gap=3)
    c.arrow((2.3, 1.2), (6.5, 1.2), color="muted", width=0.8)
    c.label((4.4, 1.2), "G_b", pos="above", size="footnotesize", gap=3)
    edge((4.7, 3), (4.7, 1.95), on=True)
    node(4.7, 3, r"\{0\}", on=True)
    node(4.7, 1.95, "0", on=True)
    edge((7.4, 3), (7.4, 1.7), on=True)
    edge((7.4, 1.7), (7.4, 0.4), on=True)
    node(7.4, 3, r"\{1\}", on=True)
    node(7.4, 1.7, "1", on=True)
    node(7.4, 0.4, "0", on=True)
