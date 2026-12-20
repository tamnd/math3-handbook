"""F7, Chapter 11, fig:idty-univalence. The map idtoeqv from paths to equivalences and its inverse ua.

The two ovals are the type of the paths from A to B in the universe and the type of the equivalences from A to B.
The dots inside are drawn for A = B = Bool: the program lists the maps from a set of two elements to itself, keeps
those with a left and a right inverse as in BiInvertible of examples/F7/idty, and finds two of them, the identity
and the negation. Univalence then gives two loops at Bool, refl and ua(not), one for each equivalence.
"""

import numpy as np

from f7idty import bijective, maps
from mhb.figlib import FULL, figure

H = 1.75
EQUIVS = [f for f in maps(2, 2) if bijective(f, 2, 2)]
assert EQUIVS == [(0, 1), (1, 0)]
NAMES = {(0, 1): r"\mathrm{id}", (1, 0): r"\mathrm{not}"}
LOOPS = {(0, 1): r"\mathrm{ref\mkern1mu l}", (1, 0): r"\mathrm{ua}(\mathrm{not})"}
LEFT, RIGHT, CY = (1.15, 0.85), (4.15, 0.85), 0.85
ALT = ("Two ovals. The left oval is the type of the paths from A to B in the universe, the right oval is the type "
       "A equivalent to B. An arrow idtoeqv goes from left to right above, and an arrow ua goes from right to left "
       "below. Under the ovals, idtoeqv of refl A is the identity of A. For A and B both Bool, the left oval holds "
       "the two loops refl and ua of not, and the right oval holds the two equivalences id and not.")


@figure("f7-idty-univalence", size=(FULL, H), alt=ALT)
def univalence(c):
    c.view(0, FULL, 0, H)
    t = np.linspace(0, 2 * np.pi, 100)
    for (cx, cy), col, title, names in ((LEFT, "series1", r"\mathrm{Id}_{\mathrm{Type}}(A, B)", LOOPS),
                                       (RIGHT, "series2", r"A \simeq B", NAMES)):
        c.region(np.stack([cx + 0.75 * np.cos(t), cy + 0.5 * np.sin(t)], axis=1), color=col, k=0.85,
                 edge=col, width=0.6)
        c.label((cx, cy + 0.5), title, pos="above", color=col)
        for k, f in enumerate(EQUIVS):
            q = (cx, cy + 0.15 - 0.3 * k)
            c.point(q, names[f], pos="right", color=col, size="footnotesize")
    c.arrow((LEFT[0] + 0.85, CY + 0.25), (RIGHT[0] - 0.85, CY + 0.25), color="ink", width=0.7)
    c.label(((LEFT[0] + RIGHT[0]) / 2, CY + 0.25), r"\mathrm{idtoeqv}", pos="above")
    c.arrow((RIGHT[0] - 0.85, CY - 0.25), (LEFT[0] + 0.85, CY - 0.25), color="ink", width=0.7)
    c.label(((LEFT[0] + RIGHT[0]) / 2, CY - 0.25), r"\mathrm{ua}", pos="below")
    c.label(((LEFT[0] + RIGHT[0]) / 2, 0.1), r"\mathrm{idtoeqv}(\mathrm{ref\mkern1mu l}_A) = \mathrm{id}_A", pos="center",
            size="footnotesize")
