"""F3, Chapter 9, fig:club-opening. A regressive function pressed down to one value.

The points 1, ..., 14 stand for limit ordinals. Each has an arrow from the diagonal down to f(alpha) < alpha. The
value gamma = 2 is taken most often, and its points are in colour: Fodor's lemma says that some value has a
stationary set of arguments.
"""

from mhb.figlib import FULL, figure

F = {1: 0, 2: 1, 3: 2, 4: 1, 5: 2, 6: 4, 7: 2, 8: 5, 9: 2, 10: 7, 11: 2, 12: 3, 13: 2, 14: 8}
GAMMA = 2
assert all(v < a for a, v in F.items())
COUNT = {v: list(F.values()).count(v) for v in F.values()}
assert max(COUNT, key=COUNT.get) == GAMMA and COUNT[GAMMA] == 6

ALT = ("A plot with alpha from 1 to 14 on the horizontal axis and the diagonal line f(alpha) = alpha dashed. Over "
       "each alpha an arrow goes down from the diagonal, or for the last five from the top edge of the plot, to the "
       "value f(alpha), which is below the diagonal. Six of the values equal gamma = 2; these points and the dashed "
       "level line at height 2 are in colour.")


@figure("f3-club-opening", size=(FULL * 0.9, 2.6), alt=ALT)
def opening(c):
    c.axes(0, 14.6, 0, 9.5, xlabel=r"\alpha", ylabel=r"f(\alpha)", xticks=(), yticks=(), zero="")
    c.segment((0, 0), (9.5, 9.5), color="muted", dash="dashed", width=0.5)
    c.label((8.9, 9.5), r"f(\alpha) = \alpha", pos="left", size="scriptsize", color="muted")
    c.segment((0, GAMMA), (14.6, GAMMA), color="accent", dash="dashed", width=0.5)
    c.label((0, GAMMA), r"\gamma", pos="left", color="accent")
    for a, v in F.items():
        top = min(a, 9.5)
        c.arrow((a, top), (a, v + 0.15), color="muted", width=0.5)
        c.point((a, v), r=2.0 if v == GAMMA else 1.4, color="accent" if v == GAMMA else "ink")
