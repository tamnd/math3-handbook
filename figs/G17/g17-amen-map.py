"""G17, Chapter 7, fig:amen-map.

Classes of finitely generated groups, each inside the next one, with one example that is not in the class before. The line
divides the amenable groups from the others.
"""

from mhb.figlib import FULL, figure

CLASSES = [
    ("finite", r"\mathbb{Z}/2"),
    ("polynomial growth", r"\mathbb{Z}^2"),
    ("virtually solvable", r"L_2"),
    ("elementary amenable", r"A_5 \wr \mathbb{Z}"),
    ("amenable", r"\mathfrak{G}"),
]
RIGHT = [0.95, 1.75, 2.55, 3.45, 4.25]
TOP = [0.6, 1.0, 1.4, 1.8, 2.2]
LINE = 4.55
ALT = ("Five rectangles, each inside the next one: finite groups with the example Z/2, polynomial growth with Z squared, "
       "virtually solvable groups with the lamplighter group, elementary amenable groups with a lamplighter group whose "
       "lamps are in A_5, and amenable groups with the group of Grigorchuk. To the right of a thick line are two "
       "rectangles: groups that contain a free group, with the example F_2, and groups without one, with the groups "
       "of Adian.")


@figure("g17-amen-map", size=(FULL, 2.5), aspect="free", alt=ALT)
def classes(c):
    c.view(-0.1, 6.45, -0.15, 2.35)
    for i in reversed(range(5)):
        x, y = RIGHT[i], TOP[i]
        c.rounded_rect(0.06 * (4 - i), 0.06 * (4 - i), x, y, 0.08, color="series1", width=0.8)
        c.label((0.06 * (4 - i) + 0.03, y - 0.19), CLASSES[i][0], pos="right", math=False, size="footnotesize")
        c.label(((x + RIGHT[i - 1]) / 2 if i else x / 2 + 0.12, 0.33 if i else 0.36 - 0.12), CLASSES[i][1], pos="center",
                color="series1")
    c.path([(LINE, -0.1), (LINE, 2.3)], color="ink", width=1.6)
    for y0, y1, words, name in ((1.2, 2.2, "no free subgroup", "B(2, 665)"), (0.0, 1.0, "free subgroup", "F_2")):
        c.rounded_rect(LINE + 0.25, y0, 6.4, y1, 0.08, color="series2", width=0.8)
        c.label((LINE + 0.3, y1 - 0.19), words, pos="right", math=False, size="footnotesize")
        c.label((LINE + 1.05, y0 + 0.36), name, pos="center", color="series2")
