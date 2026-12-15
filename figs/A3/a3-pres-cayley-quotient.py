"""A3, Chapter 11, fig:pres-cayley-quotient. The Cayley graph of Z/3 x Z/3 as the grid of Z^2 folded.

Left: a window of the grid Z^2, with each vertex (i, j) labelled by (i mod 3, j mod 3); the block 0 <= i, j <= 2 is
shaded. Right: the Cayley graph of Z/3 x Z/3 for a = (1, 0) and b = (0, 1). It is the 3 x 3 block, with the arrows
that leave the block on one side coming back on the other. The program checks that the map (i, j) -> (i mod 3, j mod 3)
sends the a edges and b edges of Z^2 onto the a edges and b edges of the quotient, and that each vertex of the quotient
has one a arrow and one b arrow going out and coming in.
"""

from mhb.figlib import FULL, figure

out = {}
for i in range(-3, 6):
    for j in range(-3, 6):
        for x, (di, dj) in (("a", (1, 0)), ("b", (0, 1))):
            e = ((i % 3, j % 3), ((i + di) % 3, (j + dj) % 3), x)
            out.setdefault(e[0], set()).add((e[2], e[1]))
assert len(out) == 9
for v, es in out.items():
    assert len(es) == 2
    assert {x for x, _ in es} == {"a", "b"}

ALT = ("Left: a grid of dots for Z squared, each labelled by its two coordinates modulo 3, with one 3 by 3 block "
       "shaded. Right: the 3 by 3 block alone, with arrows a to the right and b upward. The arrows that leave the block "
       "at the right edge come back at the left edge, and those that leave at the top come back at the bottom, drawn as "
       "dashed stubs.")


def left(c):
    c.region([(-0.3, -0.3), (2.3, -0.3), (2.3, 2.3), (-0.3, 2.3)], color="series3", k=0.85)
    for i in range(-1, 4):
        for j in range(-1, 3):
            if i < 3:
                c.segment((i + 0.15, j), (i + 0.85, j), color="series1", width=0.6, arrow="->")
            if j < 2:
                c.segment((i, j + 0.15), (i, j + 0.85), color="series2", width=0.6, arrow="->")
            c.point((i, j), r=1.4)
            c.label((i, j), "%d%d" % (i % 3, j % 3), pos="below right", size="scriptsize", gap=1.2)


def right(c):
    for i in range(3):
        for j in range(3):
            if i < 2:
                c.segment((i + 0.15, j), (i + 0.85, j), color="series1", width=0.7, arrow="->")
            if j < 2:
                c.segment((i, j + 0.15), (i, j + 0.85), color="series2", width=0.7, arrow="->")
            c.point((i, j), r=1.6)
            c.label((i, j), "%d%d" % (i, j), pos="below right", size="scriptsize", gap=1.2)
    for j in range(3):
        c.segment((2.15, j), (2.6, j), color="series1", width=0.6, dash="dashed")
        c.segment((-0.6, j), (-0.15, j), color="series1", width=0.6, dash="dashed", arrow="->")
    for i in range(3):
        c.segment((i, 2.15), (i, 2.6), color="series2", width=0.6, dash="dashed")
        c.segment((i, -0.6), (i, -0.15), color="series2", width=0.6, dash="dashed", arrow="->")


@figure("a3-pres-cayley-quotient", size=(FULL, 2.6), panels=2, alt=ALT)
def quotient(*cs):
    left(cs[0])
    right(cs[1])
