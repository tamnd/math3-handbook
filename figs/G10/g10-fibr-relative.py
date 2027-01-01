"""G10, Chapter 2, fig:fibr-relative. The lift of lem:fibr-lift-j for n = 2.

Left: the square I^2 with J^1, the closure of the boundary less the bottom edge, drawn thick; f maps the square to
B. Right: the same square for the lift f~ into E. The lift is given on J^1 (thick, first series colour). Three
grey dashed levels s_2 = 3/4, 1/2, 1/4 and three arrows pointing down show the lift built in the direction of
decreasing s_2, down to the free face s_2 = 0, drawn dashed. The program checks that J^1 is the closure of the
boundary less the bottom edge, as a union of three edges that meet the bottom edge only at its two ends.
"""

from mhb.figlib import FULL, figure

SQUARE = [(0, 0), (1, 0), (1, 1), (0, 1)]
BOTTOM = ((0, 0), (1, 0))
J1 = [((0, 0), (0, 1)), ((0, 1), (1, 1)), ((1, 1), (1, 0))]

edges = {frozenset((SQUARE[k], SQUARE[(k + 1) % 4])) for k in range(4)}
assert edges - {frozenset(BOTTOM)} == {frozenset(e) for e in J1}
ends = {p for e in J1 for p in e} & set(BOTTOM)
assert ends == {(0, 0), (1, 0)}

ALT = ("Two squares side by side. In the left square the left, top and right edges are thick and black, with the "
       "label J one; the label f from I two to B stands below. In the right square the same three edges are thick "
       "and coloured, with the label tilde f given on J one. Three grey dashed horizontal lines cross the right "
       "square, three arrows point down, and the bottom edge is dashed, with the label s two equal to zero.")


@figure("g10-fibr-relative", size=(FULL * 0.85, 2.1), panels=2, share=True, alt=ALT)
def plot(a, b):
    a.region(SQUARE, color="series1", k=0.92)
    a.segment(*BOTTOM, color="ink", width=0.6)
    for p, q in J1:
        a.segment(p, q, color="ink", width=1.8)
    a.label((0.5, 1), r"J^1", pos="above", gap=4)
    a.label((0.5, 0.5), r"I^2", pos="center")
    a.label((0.5, 0), r"f \colon I^2 \to B", pos="below", gap=5)
    a.view(-0.3, 1.3, -0.45, 1.35)

    b.region(SQUARE, color="series2", k=0.92)
    for y in (0.75, 0.5, 0.25):
        b.segment((0, y), (1, y), color="muted", width=0.5, dash="dashed")
    for x in (0.25, 0.5, 0.75):
        b.arrow((x, 0.9), (x, 0.12), color="ink", width=0.6)
    b.segment(*BOTTOM, color="ink", width=0.8, dash="dashed")
    for p, q in J1:
        b.segment(p, q, color="series1", width=1.8)
    b.label((0.5, 1), r"\tilde{f} \text{ given on } J^1", pos="above", gap=4)
    b.label((1, 0), r"s_2 = 0", pos="right", gap=4, size="footnotesize")
    b.label((0.5, 0), r"\tilde{f} \colon I^2 \to E", pos="below", gap=5)
    b.view(-0.3, 1.3, -0.45, 1.35)
