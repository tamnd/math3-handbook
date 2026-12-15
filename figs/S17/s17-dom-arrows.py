"""S17, Chapter 1, fig:dom-arrows (01-dom-machine.md).

Arrow diagrams from A = {1, 2, 3, 4} to B = {0, 1, 2, 3}. (a) x -> remainder of x^2 on division by 4, a function.
(b) 3 has two arrows. (c) 4 has no arrow.
"""
from mhb.figlib import FULL, figure

A = [1, 2, 3, 4]
B = [0, 1, 2, 3]
F = {x: x * x % 4 for x in A}
assert F == {1: 1, 2: 0, 3: 1, 4: 0}
CASES = [([(x, F[x]) for x in A], None, "a function"),
         ([(1, 1), (2, 0), (3, 1), (3, 3), (4, 0)], 3, "3 has two outputs"),
         ([(1, 1), (2, 0), (3, 1)], 4, "4 has no output")]


def ya(x):
    return 4 - x


@figure("s17-dom-arrows", size=(FULL, 1.9), panels=3, share=True, aspect="equal", alt="Three arrow diagrams. In each, a column of four numbers 1 to 4 on the left and a column 0 to 3 on the right. In the first, one arrow leaves each left number. In the second, two arrows leave the number 3. In the third, no arrow leaves the number 4.")
def arrows(*panels):
    for p, (pairs, bad, cap) in zip(panels, CASES):
        p.rounded_rect(-0.6, -0.6, 0.6, 3.6, 0.5, color="muted")
        p.rounded_rect(3.4, -0.6, 4.6, 3.6, 0.5, color="muted")
        for x in A:
            p.point((0, ya(x)), color="accent" if x == bad else "ink")
            p.label((0, ya(x)), str(x), pos="left", size="footnotesize")
        for y in B:
            p.point((4, 3 - y), color="ink")
            p.label((4, 3 - y), str(y), pos="right", size="footnotesize")
        for x, y in pairs:
            p.arrow((0.15, ya(x)), (3.85, 3 - y), color="accent" if x == bad else "ink")
        p.text((0, 4.1), "A", size="footnotesize")
        p.text((4, 4.1), "B", size="footnotesize")
        p.caption = cap
