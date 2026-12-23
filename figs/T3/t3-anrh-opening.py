"""T3, Chapter 12, fig:anrh-opening. The zeros of zeta with |t| <= 102 in the critical strip, with t to the right.

The program finds the first 30 heights by sign changes of Z(t) and checks that the 30th one is 101.3179."""

from _anzf import zeros
from mhb.figlib import FULL, figure

G = [float(g) for g in zeros(14, 102, 0.05)]
assert len(G) == 30 and abs(G[0] - 14.1347) < 1e-4 and abs(G[-1] - 101.3179) < 1e-4
B, H = 0.78, 45.0
ALT = ("A long horizontal strip between the lines sigma = 0 and sigma = 1. On the dashed middle line sigma = one half are 30 dots on the "
       "right of the point t = 0 and 30 on the left, closer together at the ends. Four hollow squares, two above and two below the "
       "middle line at the heights plus and minus 45, are an example of four symmetric points.")


@figure("t3-anrh-opening", size=(FULL, 1.75), aspect="auto", alt=ALT)
def opening(c):
    c.region([(-106, 0), (106, 0), (106, 1), (-106, 1)], k=0.88)
    c.axes(-106, 106, 0, 1, xlabel="t", ylabel=r"\sigma", xticks=[-100, -50, 50, 100], yticks=[1], origin=(0, 0), over=0.0, zero="0")
    c.construction((-106, 1), (-6, 1))
    c.construction((0, 1), (106, 1))
    c.segment((-106, 0.5), (106, 0.5), color="muted", dash="dashed", width=0.6)
    for g in G:
        c.point((g, 0.5), color="accent", r=1.5)
        c.point((-g, 0.5), color="accent", r=1.5)
    for s in (1, -1):
        for b in (B, 1 - B):
            x, d, e = s * H, 2.0, 0.041
            c.polygon([(x - d, b - e), (x + d, b - e), (x + d, b + e), (x - d, b + e)], fill="white", color="ink", width=0.8)
    c.label((H, B), r"\rho", pos="right", size="footnotesize", gap=6)
    c.label((H, 1 - B), r"1 - \bar\rho", pos="right", size="footnotesize", gap=6)
    c.label((-H, B), r"\bar\rho", pos="left", size="footnotesize", gap=6)
    c.label((-H, 1 - B), r"1 - \rho", pos="left", size="footnotesize", gap=6)
