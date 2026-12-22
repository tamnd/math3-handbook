"""N11, Chapter 3, fig:ewk-opening. A wall of two layers: the temperature, the conductivity, the slope and the flux.

The layers have the width 1/2 and the conductivities 1 and 4. The flux is 1.6, and the temperature at the joint is
0.2. The program computes them from the resistances and checks the slopes.
"""

from mhb.figlib import FULL, figure

A = (1.0, 4.0)
Q = 1 / (0.5 / A[0] + 0.5 / A[1])
MID = 1 - Q * 0.5 / A[0]
SLOPE = (Q / A[0], Q / A[1])
assert abs(Q - 1.6) < 1e-12 and abs(MID - 0.2) < 1e-12
assert abs(MID - SLOPE[1] * 0.5) < 1e-12

ALT = ("Two panels over the depth x from 0 to 1, with a dotted line at the joint x = 0.5. (a) The temperature falls "
       "from 1 to 0.2 in the left layer and from 0.2 to 0 in the right layer, along two segments with a corner at "
       "the joint. (b) The conductivity A jumps from 1 to 4, the slope jumps down from 1.6 to 0.4, and the flux q is"
       " a dashed line at the height 1.6 through both layers.")


@figure("n11-ewk-opening", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.polygon([(0, 0), (0.5, 0), (0.5, 1.1), (0, 1.1)], fill="light!35", color="light!35", width=0.2, layer=0)
    one.axes(0, 1, 0, 1.1, xlabel="x", ylabel="u", xticks=[0.5, 1], yticks=[0.2, 1],
             xticklabels=[r"\tfrac12", "1"], over=0.08)
    one.segment((0.5, 0), (0.5, 1.1), color="muted", width=0.6, dash="dotted")
    one.path([(0, 1), (0.5, MID), (1, 0)], color="accent", width=1.4)
    one.point((0.5, MID), color="accent", r=1.6)
    one.label((0.25, 0.0), "A = 1", pos="above", size="footnotesize", gap=4)
    one.label((0.78, 0.45), "A = 4", pos="center", size="footnotesize")
    two.polygon([(0, 0), (0.5, 0), (0.5, 4.4), (0, 4.4)], fill="light!35", color="light!35", width=0.2, layer=0)
    two.axes(0, 1, 0, 4.4, xlabel="x", ylabel="", xticks=[0.5, 1], yticks=[1, 1.6, 4],
             xticklabels=[r"\tfrac12", "1"], over=0.08)
    two.segment((0.5, 0), (0.5, 4.4), color="muted", width=0.6, dash="dotted")
    two.segment((0, A[0]), (0.5, A[0]), color="ink", width=1.3)
    two.segment((0.5, A[1]), (1, A[1]), color="ink", width=1.3)
    two.segment((0, SLOPE[0]), (0.5, SLOPE[0]), color="muted", width=2.2)
    two.segment((0.5, SLOPE[1]), (1, SLOPE[1]), color="muted", width=2.2)
    two.segment((0, Q), (1, Q), color="accent", width=1.3, dash="dashed")
    two.label((0.75, A[1]), "A", pos="below", size="footnotesize", gap=3)
    two.label((0.25, A[0]), "A", pos="below", size="footnotesize", gap=3)
    two.label((0.75, SLOPE[1]), "|u'|", pos="above", size="footnotesize", gap=3)
    two.label((0.25, SLOPE[0]), "|u'|", pos="above", size="footnotesize", gap=3)
    two.label((0.75, Q), "q", pos="above", size="footnotesize", gap=3)
