"""C5, Chapter 1, fig:dmx-opening. The 342 penguins with all four body measurements in the plane of bill length
and flipper length, one mark for each species: Adelie filled dots, Chinstrap hollow dots, Gentoo crosses. The
program checks the counts 151, 68 and 123 and the mean bill and flipper lengths of the species, (38.79, 189.95),
(48.83, 195.82) and (47.50, 217.19) mm."""

import numpy as np

from _dmx import PENGUIN_SPECIES, mark, penguins
from mhb.figlib import WIDE, figure

X, SP = penguins()
COUNTS = [sum(s == t for s in SP) for t in PENGUIN_SPECIES]
MEANS = [X[[s == t for s in SP]][:, [0, 2]].mean(0) for t in PENGUIN_SPECIES]
assert COUNTS == [151, 68, 123]
assert np.allclose(MEANS, [(38.79, 189.95), (48.83, 195.82), (47.50, 217.19)], atol=0.005)
assert (X[:, 0].min(), X[:, 0].max(), X[:, 2].min(), X[:, 2].max()) == (32.1, 59.6, 172, 231)

ALT = ("A scatter plot of 342 points with bill length from 32 to 60 mm across and flipper length from 172 to 231 mm "
       "up. Three groups appear. Adelie birds, filled dots, sit at short bills and short flippers. Chinstrap birds, "
       "hollow dots, have long bills and short flippers. Gentoo birds, crosses, have long bills and long flippers.")


@figure("c5-dmx-opening", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def opening(c):
    c.axes(30, 62, 168, 235, xlabel=r"\text{bill (mm)}", ylabel=r"\text{flipper (mm)}",
           xticks=[35, 40, 45, 50, 55, 60], yticks=[180, 200, 220], origin=(30, 168), zero="", over=1.2)
    for x, s in zip(X, SP):
        mark(c, (x[0], x[2]), PENGUIN_SPECIES.index(s), 0.2, 0.75)
    c.text((34.5, 207), "Adelie", color="series1", size="footnotesize")
    c.text((56.5, 186), "Chinstrap", color="series2", size="footnotesize")
    c.text((40.5, 226), "Gentoo", color="series3", size="footnotesize")
