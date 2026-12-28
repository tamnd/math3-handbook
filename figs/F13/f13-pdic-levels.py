"""F13, Chapter 11, fig:pdic-levels. The levels of sets as shelves, with one definition on each of three shelves.
"""

from mhb.figlib import FULL, figure

SHELVES = [("0", 0), ("1", 1), ("2", 2), (None, 3), (r"\omega", 4)]
BOX = {0: [r"x + x = 6", r"\exists y \, (x = 2y)", r"X(x)"], 1: [r"\forall X^1 (\dots)"], 2: [r"\forall X^2 (\dots)"], 4: [r"\forall X^{\omega} (\dots)"]}
# The brace of a quantifier with the index b covers the shelves below b, that is the shelves 0, ..., b - 1, and for omega all finite ones.
SEES = {1: 1, 2: 2, 4: 4}

HI = 2.75
ALT = ("Shelves one above the other, numbered from below 0, 1, 2, then dots, then omega. On shelf 0 there are three boxes with formulas without quantifiers over sets. On each of the shelves 1, 2 and omega stands one box "
       "with a formula that begins with a quantifier over sets with the index of the shelf. The box on shelf 1 is called M. To the right of the shelves are three braces, one for each of these quantifiers. "
       "The brace of the index 1 covers shelf 0, the brace of the index 2 covers the shelves 0 and 1, and the brace of the index omega covers the shelves 0, 1, 2 and the dots, up to just below shelf omega.")


@figure("f13-pdic-levels", size=(FULL, HI), alt=ALT)
def levels(c):
    w, h = (FULL - 0.12) * 2.54, (HI - 0.12) * 2.54
    c.view(0, w, 0, h)
    y0, dy = 0.2, 1.4
    left, right = 1.2, 8.4
    for name, k in SHELVES:
        y = y0 + dy * k
        if name is None:
            for x in (0.5, (left + right) / 2):
                c.label((x, y + 0.2), r"\vdots", pos="center", size="small", color="muted")
            continue
        c.segment((left, y), (right, y), color="ink", width=1.2)
        c.label((0.5, y + 0.38), name, pos="center", size="small")
        x = left + 0.25
        for t in BOX[k]:
            c.rounded_rect(x, y + 0.08, x + 2.0, y + 0.74, 0.08, color="accent" if k else "muted", width=0.9, fill="white", layer=4)
            c.label((x + 1.0, y + 0.41), t, pos="center", size="footnotesize")
            x += 2.2
        if k == 1:
            c.label((x - 0.1, y + 0.41), "M", pos="right", size="small", color="accent", gap=0)
    for x, (k, n) in zip((8.75, 10.15, 11.65), SEES.items()):
        name = next(t for t, s in SHELVES if s == k)
        c.brace((x, y0 + dy * n - 0.25), (x, y0), rf"\forall X^{{{name}}}", color="accent", size="small")
