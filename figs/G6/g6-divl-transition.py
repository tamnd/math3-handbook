"""G6, Chapter 5, fig:divl-transition. Two trivial strips and the transition function between them.

The left strip is U_i x C and the right one U_j x C, with C drawn as a vertical interval. The darker parts lie over
the overlap of U_i and U_j. Over p the coordinate s_j = 0.42 in the right strip goes to s_i = g_ij(p) s_j in the left
one with g_ij(p) = 1.7. The program checks the relation, and that p has the same place in both copies of the overlap.
"""

from mhb.figlib import FULL, figure

LI, RI, LJ, RJ, OV, H = 0.0, 2.5, 3.7, 6.2, 0.95, 1.0      # the ends of the strips, the overlap and the height
G, SJ = 1.7, 0.42
SI = G * SJ
PI, PJ = RI - OV + 0.45, LJ + 0.45
assert abs(SI - G * SJ) < 1e-15 and SI < H
assert abs((PI - (RI - OV)) - (PJ - LJ)) < 1e-12 and 0.45 < OV

ALT = ("Two tinted rectangles side by side, marked U i times C and U j times C, each with a horizontal zero line. "
       "The right part of the first and the left part of the second are darker. In each of them a vertical line "
       "stands over a point p. On it a dot s j is in the right rectangle and a dot s i, higher up, in the left one. "
       "An arrow marked g i j of p goes from s j to s i.")


@figure("g6-divl-transition", size=(FULL * 0.85, 1.75), alt=ALT)
def plot(c):
    for a, b, u, v, p, s, i in ((LI, RI, RI - OV, RI, PI, SI, "i"), (LJ, RJ, LJ, LJ + OV, PJ, SJ, "j")):
        c.region([(a, -H), (b, -H), (b, H), (a, H)], color="accent", k=0.92)
        c.region([(u, -H), (v, -H), (v, H), (u, H)], color="accent", k=0.78)
        c.segment((a, 0), (b, 0), color="muted", width=0.6)
        c.segment((p, -H), (p, H), color="ink", width=0.7)
        c.segment((a, -H - 0.3), (b, -H - 0.3), color="ink", width=1.0)
        c.segment((u, -H - 0.3), (v, -H - 0.3), color="accent", width=2.0)
        c.point((p, -H - 0.3), "p", pos="below", r=1.7, size="footnotesize")
        c.label(((a + b) / 2, H), rf"U_{i} \times \mathbb{{C}}", pos="above", size="footnotesize")
        x = a + 0.6 if i == "i" else b - 0.6
        c.label((x, -H - 0.3), f"U_{i}", pos="below", size="footnotesize")
    c.arrow((PJ, SJ), (PI, SI), color="accent", width=1.0)
    c.label(((RI + LJ) / 2, (SI + SJ) / 2), "g_{ij}(p)", pos="above", size="footnotesize", gap=5)
    c.point((PJ, SJ), r=2.2)
    c.point((PI, SI), r=2.2)
    c.label((PJ, SJ), "s_j", pos="right", size="footnotesize", gap=4)
    c.label((PI, SI), "s_i", pos="left", size="footnotesize", gap=4)
