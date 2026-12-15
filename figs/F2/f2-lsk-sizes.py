"""F2, Chapter 8, fig:lsk-sizes. The sizes of the models of a theory with an infinite model in a countable language:
finite sizes (if any), countable, the size of R, the size of P(R) and larger. Arrows show the moves that compactness,
the downward theorem and the upward theorem make.

The positions are in increasing order of size: finite < countable < |R| < |P(R)| (Cantor's theorem, F1).
"""

from mhb.figlib import FULL, figure

SIZES = [(r"1, 2, 3, \dots", 1.6), (r"\text{countable}", 5.0), (r"|\mathbb{R}|", 7.6), (r"|\mathcal{P}(\mathbb{R})|", 10.0)]
assert [x for _, x in SIZES] == sorted(x for _, x in SIZES)

ALT = ("A horizontal line of sizes, from left to right: the finite sizes 1, 2, 3 and so on; countable; the size of R; "
       "the size of the power set of R; dots. Above the line, a muted arrow from the finite sizes to countable is "
       "labelled compactness, and accent arrows from countable to the size of R and to the size of the power set of R "
       "are labelled upward. Below the line, an ink arrow from the size of the power set of R back to countable is "
       "labelled downward. A note says that all these models satisfy the same sentences.")

H_IN = 1.6


@figure("f2-lsk-sizes", size=(FULL, H_IN), alt=ALT)
def sizes(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    yl = 1.75
    c.segment((0.3, yl), (W - 0.6, yl), color="light", width=0.5)
    for k, (t, x) in enumerate(SIZES):
        c.point((x, yl), color="muted" if k == 0 else "ink")
        c.label((x, yl), t, pos="below", size="footnotesize")
    c.label((W - 0.35, yl), r"\dots", pos="center", size="small")
    xf, xc, xr, xp = (x for _, x in SIZES)
    c.path([(xf, yl + 0.2), ((xf + xc) / 2, yl + 0.75), (xc - 0.1, yl + 0.2)], color="muted", width=0.5, arrow="->")
    c.text(((xf + xc) / 2, yl + 1.05), "compactness", size="footnotesize", color="muted")
    c.path([(xc + 0.25, yl + 0.15), ((xc + xr) / 2, yl + 0.6), (xr - 0.1, yl + 0.2)], color="accent", width=0.5,
           arrow="->")
    c.path([(xc, yl + 0.3), ((xc + xp) / 2, yl + 1.2), (xp - 0.1, yl + 0.2)], color="accent", width=0.5,
           arrow="->")
    c.text(((xc + xp) / 2, yl + 1.45), "upward", size="footnotesize", color="accent")
    c.path([(xp - 0.1, yl - 0.55), ((xc + xp) / 2, yl - 1.1), (xc + 0.1, yl - 0.55)], color="ink", width=0.5,
           arrow="->")
    c.text(((xc + xp) / 2, yl - 1.4), "downward", size="footnotesize")
    c.text((xf, 0.3), "all models satisfy the same sentences", pos="right", size="footnotesize", color="muted")
