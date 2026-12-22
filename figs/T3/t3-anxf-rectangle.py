"""T3, Chapter 7, fig:anxf-rectangle. The contour of the proof of the explicit formula, not to scale in the height."""

from _anxf import heights
from mhb.figlib import FULL, figure

G = heights(100)[:3]
H, U, B = 28.0, -5.0, 1.45
assert G[2] < H < 30.4 and U % 2 == 1
ALT = ("A rectangle in the complex plane with the right side at sigma = b, a little to the right of 1, and the left side at sigma = minus "
       "U. It contains dots at 1, 0, minus 2 and minus 4 on the real axis, and three dots above and three below the axis on the "
       "dashed line sigma = one half. The strip from 0 to 1 is light. Arrows show the direction counterclockwise.")


@figure("t3-anxf-rectangle", size=(FULL * 0.72, 3.2), aspect="auto", alt=ALT)
def rectangle(c):
    c.region([(0, -34), (1, -34), (1, 34), (0, 34)], k=0.88)
    c.axes(-6, 2.2, -34, 34, xlabel=r"\sigma", ylabel="t", xticks=(), yticks=(), over=0.2, zero="")
    c.segment((0.5, -34), (0.5, 34), color="muted", dash="dashed", width=0.6)
    c.arrow((B, -H), (B, H * 0.28), color="accent", width=1.3)
    c.segment((B, H * 0.2), (B, H), color="accent", width=1.3)
    for p, q in (((B, H), (U, H)), ((U, H), (U, -H)), ((U, -H), (B, -H))):
        m = (p[0] * 0.45 + q[0] * 0.55, p[1] * 0.45 + q[1] * 0.55)
        c.arrow(p, m, color="ink", width=1.0)
        c.segment(m, q, color="ink", width=1.0)
    for x, s, pos in ((1, "1", "below right"), (0, "0", "below left"), (-2, "-2", "below"), (-4, "-4", "below")):
        c.point((x, 0), s, pos=pos, size="footnotesize")
    for g in G:
        c.point((0.5, float(g)), color="series2", r=1.8)
        c.point((0.5, -float(g)), color="series2", r=1.8)
    c.label((B, H), r"b + iT_1", pos="right", size="footnotesize")
    c.label((B, -H), r"b - iT_1", pos="right", size="footnotesize")
    c.label((U, H), r"-U + iT_1", pos="above", size="footnotesize")
    c.label((U, -H), r"-U - iT_1", pos="below", size="footnotesize")
