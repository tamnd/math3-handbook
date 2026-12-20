"""A3, Chapter 9, fig:jh-proof-diamond. The step of the proof of the Jordan-Hölder theorem.

G_1 and H_1 are two different maximal normal subgroups of G, and K = G_1 ∩ H_1. Then G_1 H_1 = G, and the second
isomorphism theorem gives G/G_1 ≅ H_1/K and G/H_1 ≅ G_1/K: the opposite sides of the diamond carry isomorphic
factors, drawn in the same colour. Below K a composition series of K runs down to {e}; below G_1 and H_1 their own
series run down as well. The program checks the diamond on the example G = Z/6, G_1 = <2>, H_1 = <3>, K = {0}.
"""

from mhb.figlib import FULL, figure

G = frozenset(range(6))
G1 = frozenset({0, 2, 4})
H1 = frozenset({0, 3})
K = G1 & H1
assert K == frozenset({0}) and frozenset((a + b) % 6 for a in G1 for b in H1) == G
assert len(G) // len(G1) == len(H1) // len(K) and len(G) // len(H1) == len(G1) // len(K)

ALT = ("A diamond with G at the top, G_1 at the left, H_1 at the right and K, the intersection of G_1 and H_1, at "
       "the bottom. The sides from G to G_1 and from H_1 to K have one colour, and the sides from G to H_1 and from "
       "G_1 to K have another, for the isomorphic factor groups. Dashed lines run from G_1, from K and from H_1 down "
       "to the trivial group at the bottom.")

P = {"G": (0, 3), "G1": (-1.3, 2), "H1": (1.3, 2), "K": (0, 1), "e": (0, -0.4)}


@figure("a3-jh-proof-diamond", size=(FULL, 2.6), alt=ALT)
def diamond(c):
    c.segment(P["G"], P["G1"], color="series1", width=1.4)
    c.segment(P["H1"], P["K"], color="series1", width=1.4)
    c.segment(P["G"], P["H1"], color="series2", width=1.4)
    c.segment(P["G1"], P["K"], color="series2", width=1.4)
    c.label((-0.65, 2.5), r"G/G_1", pos="above left", size="footnotesize", color="series1")
    c.label((0.65, 1.5), r"H_1/K", pos="below right", size="footnotesize", color="series1")
    c.label((0.65, 2.5), r"G/H_1", pos="above right", size="footnotesize", color="series2")
    c.label((-0.65, 1.5), r"G_1/K", pos="below left", size="footnotesize", color="series2")
    c.path([P["G1"], (-1.6, 0.8), P["e"]], color="muted", dash="dashed", width=0.8)
    c.path([P["H1"], (1.6, 0.8), P["e"]], color="muted", dash="dashed", width=0.8)
    c.segment(P["K"], P["e"], color="muted", dash="dashed", width=0.8)
    c.label((-1.6, 0.8), r"G_2, \dots", pos="left", size="scriptsize", color="muted")
    c.label((1.6, 0.8), r"H_2, \dots", pos="right", size="scriptsize", color="muted")
    c.label((0, 0.3), r"K_1, \dots", pos="right", size="scriptsize", color="muted")
    for key, lab, pos in (("G", "G", "above"), ("G1", "G_1", "left"), ("H1", "H_1", "right"),
                          ("K", r"K = G_1 \cap H_1", "below right"), ("e", r"\{e\}", "below")):
        c.point(P[key], color="ink", r=2.0)
        c.label(P[key], lab, pos=pos, size="footnotesize")
