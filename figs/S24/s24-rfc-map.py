"""S24, Chapter 12, fig:rfc-map (05-rfc-review.md).

A map of the book. Four blocks of chapters: functions (Chapters 1 to 3), curves (Chapters 4 to 7), limits, slopes and
areas (Chapters 8 to 10), and models with this chapter (Chapters 11 and 12). Arrows lead from the blocks to the
books that continue them: the first three blocks to N1 Calculus, and the models to A1 Linear Algebra (the best
line through data) and to F1 Proofs.
"""
from mhb.figlib import FULL, figure, tint

BLOCKS = (("functions", "Chapters 1 to 3", 0.0), ("curves", "Chapters 4 to 7", 3.0),
          ("slopes and areas", "Chapters 8 to 10", 6.0), ("models, review", "Chapters 11, 12", 9.0))
NEXT = (("N1 Calculus", 1.5, 6.2), ("A1 Linear Algebra", 6.4, 9.2), ("F1 Proofs", 9.4, 11.5))   # room for the vi names
assert len(BLOCKS) == 4 and BLOCKS[-1][2] - BLOCKS[0][2] == 9.0

ALT = ("Four boxes in a row: functions, Chapters 1 to 3; curves, Chapters 4 to 7; slopes and areas, Chapters 8 to "
       "10; models and review, Chapters 11 and 12. Below them, three boxes: N1 Calculus, A1 Linear Algebra and F1 "
       "Proofs. Arrows go from the first three chapter boxes down to N1, and from the last box to A1 and to F1.")


@figure("s24-rfc-map", size=(FULL, 1.5), aspect="equal", alt=ALT)
def bookmap(c):
    for name, sub, x in BLOCKS:
        c.rounded_rect(x, 1.6, x + 2.5, 3.0, 0.2, color="accent", width=0.8, fill=tint("accent", 0.88))
        c.label((x + 1.25, 2.55), name, math=False, pos="center", size="footnotesize")
        c.label((x + 1.25, 2.05), sub, math=False, pos="center", size="scriptsize", color="muted")
    for i in range(3):
        x = BLOCKS[i][2] + 2.5
        c.arrow((x, 2.3), (x + 0.5, 2.3), color="muted", width=0.6)
    for name, x0, x1 in NEXT:
        c.rounded_rect(x0, -0.5, x1, 0.4, 0.2, color="ink", width=0.7)
        c.label(((x0 + x1) / 2, -0.05), name, math=False, pos="center", size="footnotesize")
    for p, q in (((1.25, 1.55), (2.2, 0.45)), ((4.25, 1.55), (4.25, 0.45)), ((7.25, 1.55), (6.0, 0.45)),
                 ((9.9, 1.55), (8.4, 0.45)), ((10.75, 1.55), (10.7, 0.45))):
        c.arrow(p, q, color="muted", width=0.5)
