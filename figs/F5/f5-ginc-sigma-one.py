"""F5, Chapter 9, fig:ginc-sigma-one. A Sigma_1 sentence is checked by a search for a witness.

The top row decides the bounded part x * x = 49 for x = 0, 1, 2, ... and stops at the witness 7, as Search does in
the test TestSearch. The bottom row does the same for 50: x * x skips 50 between 7 and 8 and grows after, so the
search never stops. The program checks both.
"""

from mhb.figlib import FULL, figure, tint

FIRST = next(x for x in range(100) if x * x == 49)
assert FIRST == 7
assert all(x * x != 50 for x in range(51)) and 7 * 7 < 50 < 8 * 8
SHOWN = 10

ALT = ("Two rows of cells for x = 0 to 9. In the top row, for the sentence exists x with x times x = 49, the cells "
       "show the squares 0, 1, 4, 9, 16, 25, 36 in grey and 49 in a shaded cell at x = 7, with the words witness 7; "
       "no cells come after it. In the bottom row, for 50, all the squares from 0 to 81 are in grey and dots say "
       "that the search goes on.")


@figure("f5-ginc-sigma-one", size=(FULL * 0.9, 1.6), alt=ALT)
def sigma_one(c):
    c.view(-3.0, 11.2, -1.75, 0.95)
    for x in range(SHOWN):
        c.label((x + 0.5, 0.7), f"x = {x}" if x == 0 else str(x), pos="center", size="scriptsize", color="muted")
    for y, target, name in ((0.0, 49, r"\exists x \, (x \cdot x = \overline{49})"),
                            (-1.1, 50, r"\exists x \, (x \cdot x = \overline{50})")):
        c.label((-0.15, y), name, pos="left", size="scriptsize")
        for x in range(SHOWN):
            if target == 49 and x > FIRST:
                continue
            hit = x * x == target
            c.rounded_rect(x + 0.06, y - 0.3, x + 0.94, y + 0.3, 0.08, color="accent" if hit else "light",
                           width=0.5, fill=tint("accent", 0.85) if hit else None)
            c.label((x + 0.5, y), str(x * x), pos="center", size="scriptsize",
                    color="accent" if hit else "muted")
        if target == 49:
            c.label((FIRST + 1.2, y), r"\text{witness } 7", pos="right", size="scriptsize", color="accent")
        else:
            c.label((SHOWN + 0.1, y), r"\dots", pos="right", size="scriptsize", color="muted")
