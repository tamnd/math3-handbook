"""F9, Chapter 11, fig:dsdt-perfect. A tree of big nodes that split."""

from mhb.figlib import FULL, figure

DEPTH = 4


def place(e):
    return sum((1 if b else -1) * 4.0 / 2 ** i for i, b in enumerate(e)), -float(len(e))


NODES = [()]
for n in range(DEPTH):
    NODES += [e + (b,) for e in NODES if len(e) == n for b in (0, 1)]
assert len(NODES) == 2 ** (DEPTH + 1) - 1

# Thin nodes: the big node at which they hang, the horizontal step.
THIN = [((), 0.0), ((0,), -3.2), ((1,), 3.2), ((0, 1), 0.0), ((1, 0), 0.0)]

ALT = ("A tree with the root at the top. Each filled node has two edges to two filled nodes on the next level, for four "
       "levels, and dots show that it goes on. At some of the filled nodes a thin edge leads to a small hollow node, "
       "from which nothing goes on.")


@figure("f9-dsdt-perfect", size=(FULL * 0.85, 2.3), alt=ALT)
def perfect(c):
    for e, dx in THIN:
        x, y = place(e)
        q = (x + dx * 0.55, y - 0.62)
        c.segment((x, y), q, color="muted", width=0.6)
        c.point(q, color="muted", hollow=True, r=1.7)
    for e in NODES:
        if e:
            c.segment(place(e[:-1]), place(e), color="accent", width=1.2)
    for e in NODES:
        c.point(place(e), color="ink", r=2.0)
    for e in NODES:
        if len(e) == DEPTH:
            x, y = place(e)
            c.label((x, y), r"\vdots", pos="below", size="scriptsize", gap=2)
    c.label(place(()), r"p_\emptyset", pos="above", size="footnotesize", gap=4)
    c.label(place((0,)), r"p_0", pos="above left", size="footnotesize", gap=3)
    c.label(place((1,)), r"p_1", pos="above right", size="footnotesize", gap=3)
    c.text((-6.6, 0.0), "filled: big", size="scriptsize")
    c.text((-6.6, -0.45), "hollow: countable piece", size="scriptsize", color="muted")
