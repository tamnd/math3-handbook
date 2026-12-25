"""A10, Chapter 12, fig:dcat-injectives. Classes of quasi-isomorphic complexes, and the strip of the injective ones."""

from mhb.figlib import FULL, figure

COLUMNS = {0.8: (-0.9, 0.75, 1.5, 2.25), 2.9: (0.8, 1.55, 2.4), 5.0: (-0.7, 0.7, 1.4, 2.1, 2.6), 7.1: (0.9, 1.7, 2.35)}

ALT = ("A large rectangle with the name K plus of A. Four columns of dots stand in it, and the dots of each column are "
       "joined by a line. A colored horizontal strip with the name K plus of Inj A crosses the rectangle, and each column "
       "has one colored dot in it. Below the rectangle is a line with four dots, one under each column, with the name D "
       "plus of A. An arrow Q goes down from the rectangle to the line.")


@figure("a10-dcat-injectives", size=(FULL, 2.7), alt=ALT)
def injectives(c):
    c.rounded_rect(-0.2, -1.35, 8.1, 3.05, 0.2, color="muted", width=0.8)
    c.region([(-0.2, -0.3), (8.1, -0.3), (8.1, 0.3), (-0.2, 0.3)], color="accent", k=0.85)
    for x, ys in COLUMNS.items():
        c.segment((x, min(0, *ys)), (x, max(ys)), color="muted", width=0.8)
        for y in ys:
            c.point((x, y), r=2.2)
        c.point((x, 0), r=2.8, color="accent")
        c.point((x, -2.5), r=2.8)
    c.segment((-0.2, -2.5), (8.1, -2.5), color="muted", width=0.8)
    for x in COLUMNS:
        c.point((x, -2.5), r=2.8)
    c.label((8.35, 1.7), r"\mathsf{K}^+(\mathcal{A})", pos="right", gap=0)
    c.label((8.35, 0), r"\mathsf{K}^+(\operatorname{Inj}\mathcal{A})", pos="right", color="accent", gap=0)
    c.label((8.35, -2.5), r"\mathsf{D}^+(\mathcal{A})", pos="right", gap=0)
    c.arrow((3.95, -1.5), (3.95, -2.25), width=1.1)
    c.label((3.95, -1.87), "Q", pos="right", size="small", gap=4)
