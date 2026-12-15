"""S22, Chapter 1, fig:sty-design.

The plan of a randomized controlled experiment: the volunteers are split by chance into a treatment group and a
control group, the groups are treated, and the results are compared.
"""
from mhb.figlib import FULL, figure, tint


def box(c, x, y, w, words, k=0.9):
    c.rounded_rect(x - w / 2, y - 0.3, x + w / 2, y + 0.3, 0.12, color="ink", width=0.6, fill=tint("accent", k))
    c.text((x, y), words)


@figure("s22-sty-design", size=(FULL, 1.45), alt="A flow chart. A box of volunteers on the left has two arrows marked by chance, to a box treatment group above and a box control group below. These lead to the boxes vaccine and placebo, and both lead to a box compare the rates on the right.")
def design(c):
    box(c, 0, 0, 1.9, "volunteers", k=0.95)
    box(c, 3.2, 0.55, 2.2, "treatment group", k=0.75)
    box(c, 3.2, -0.55, 2.2, "control group", k=0.95)
    box(c, 6.1, 0.55, 1.6, "vaccine", k=0.75)
    box(c, 6.1, -0.55, 1.6, "placebo", k=0.95)
    box(c, 9.0, 0, 2.0, "compare rates", k=0.95)
    c.arrow((0.95, 0.12), (2.1, 0.55))
    c.arrow((0.95, -0.12), (2.1, -0.55))
    c.text((1.45, 0), "by chance", size="footnotesize", color="accent")
    c.arrow((4.3, 0.55), (5.3, 0.55))
    c.arrow((4.3, -0.55), (5.3, -0.55))
    c.arrow((6.9, 0.55), (8.0, 0.12))
    c.arrow((6.9, -0.55), (8.0, -0.12))
