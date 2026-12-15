"""F2, Chapter 8, fig:lsk-skolem-hull. The stages A_0, A_1, A_2 of the proof of thm:lsk-downward inside B, with arrows
for values of Skolem functions from one stage into the next.

The program checks that each arrow starts in a stage A_k and ends in A_{k+1}, outside A_k.
"""

from mhb.figlib import FULL, figure

STAGES = [(0.6, 0.85, 2.2, 2.3), (0.4, 0.55, 4.6, 2.6), (0.2, 0.25, 6.8, 2.9)]
ARROWS = [((1.0, 2.0), (3.5, 2.1), 0), ((1.0, 1.45), (3.4, 1.35), 0), ((3.5, 2.1), (5.7, 1.8), 1),
          ((1.7, 1.75), (5.8, 0.9), 1)]


def stage(p):
    return min(k for k, (x0, y0, x1, y1) in enumerate(STAGES) if x0 < p[0] < x1 and y0 < p[1] < y1)


assert all(stage(p) <= k and stage(q) == k + 1 for p, q, k in ARROWS)

ALT = ("A large box B. Inside it, three nested boxes: A 0, A 1 and A 2, each larger than the "
       "one before. Points in A 0 send arrows labelled f phi to points in A 1 outside A 0, and points in A 1 send arrows "
       "to points in A 2 outside A 1. Dots to the right of A 2 stand for the later stages. A note says that A is the "
       "union of the stages, a countable elementary substructure.")

H_IN = 1.45


@figure("f2-lsk-skolem-hull", size=(FULL, H_IN), alt=ALT)
def hull(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    c.rounded_rect(0.05, 0.05, W - 0.05, H - 0.05, 0.2, color="muted", width=0.5)
    c.label((W - 0.2, H - 0.15), r"\mathfrak{B}", pos="below left", size="small", color="muted")
    for k, (x0, y0, x1, y1) in enumerate(STAGES):
        c.rounded_rect(x0, y0, x1, y1, 0.2, color="accent" if k == 0 else "ink", width=0.5)
        c.label((x1 - 0.1, y0 + 0.05), rf"A_{k}", pos="above left", size="footnotesize")
    for p, q, k in ARROWS:
        c.point(p, color="accent" if k == 0 else "ink")
        c.point(q)
        c.arrow(p, q, color="muted", width=0.4)
    c.label((2.75, 2.35), r"f_{\varphi}", pos="center", size="footnotesize", color="muted")
    c.label((7.3, 1.6), r"\dots", pos="center", size="small")
    c.label((8.0, 2.0), r"A = \textstyle\bigcup_k A_k", pos="right", size="small", gap=0)
    c.text((8.0, 1.35), "countable, and", pos="right", size="footnotesize", color="muted")
    c.label((8.0, 0.85), r"\mathfrak{A} \preccurlyeq \mathfrak{B}", pos="right", size="footnotesize", gap=0)
