"""S17, Chapter 6, fig:finv-arrows (02-finv-inverse.md).

(a) f on {1, 2, 3, 4}: 1->3, 2->1, 3->4, 4->2. (b) the reversed arrows of f^{-1}.
(c) g: 1->2, 2->4, 3->2, 4->1, not one-to-one since g(1) = g(3) = 2.
"""
from mhb.figlib import FULL, figure

F = {1: 3, 2: 1, 3: 4, 4: 2}
G = {1: 2, 2: 4, 3: 2, 4: 1}
FINV = {v: k for k, v in F.items()}
assert FINV == {3: 1, 1: 2, 4: 3, 2: 4} and len(set(F.values())) == 4
assert G[1] == G[3] == 2


def y(n):
    return 5 - n


def columns(a):
    for col in (0, 5):
        a.rounded_rect(col - 0.8, 0.3, col + 0.8, 4.7, 0.4, color="muted")
        for n in range(1, 5):
            a.text((col, y(n)), str(n))


@figure("s17-finv-arrows", size=(FULL, 2.3), panels=3, share=False, aspect="auto", alt="Three pictures, each with two columns of the numbers 1 to 4. Left: arrows of f from the left column to the right column, 1 to 3, 2 to 1, 3 to 4 and 4 to 2. Middle: the same arrows reversed, from the right column to the left column, labelled f inverse. Right: arrows of g, 1 to 2, 2 to 4, 3 to 2 and 4 to 1; two arrows end at 2.")
def arrows(a, b, c):
    columns(a)
    for x, v in F.items():
        a.arrow((0.5, y(x)), (4.5, y(v)), color="ink")
    a.label((2.5, 5.2), "f", pos="center")
    a.caption = "the function $f$"
    columns(b)
    for x, v in F.items():
        b.arrow((4.5, y(v)), (0.5, y(x)), color="accent")
    b.label((2.5, 5.2), "f^{-1}", pos="center", color="accent")
    b.caption = "the reversed arrows"
    columns(c)
    for x, v in G.items():
        c.arrow((0.5, y(x)), (4.5, y(v)), color="ink")
    c.label((2.5, 5.2), "g", pos="center")
    c.caption = "two arrows end at 2"
