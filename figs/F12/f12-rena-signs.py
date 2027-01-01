"""F12, Chapter 7, fig:rena-signs. The signs of the opened sources of Chapter 7 in a table: the sign as printed, its
meaning in modern words, and the book, the year of the print and the page or folio. The places are those of
Sections 7.9 and 7.2 to 7.8: Boncompagni 1862, p. 234 (Flos); Tartaglia, Quesiti 1554, fol. 120v; Cardano, Ars Magna
1545, fol. 30r and 66r; Bombelli, Algebra 1572, pp. 169 and 293; Recorde, Whetstone of Witte 1557, sig. Ff1v; Viete,
Isagoge 1591, fol. 5v and 7r. Recorde's sign and Viete's sign for a difference are drawn as two long parallel lines,
as in the prints; the printed lines are much longer than our sign of equality. The program checks that each text
fits its column."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

LINES = "=="  # a cell drawn as two long parallel lines, not as text
# (sign, meaning, place); a sign or a meaning in $...$ is math. Each group is one book.
GROUPS = [
    [("minuta .xxii.", "22 sixtieths", "Flos, ed. 1862, p. 234")],
    [("cubo, cose, numero", "cube, things, number", "Quesiti 1554, fol. 120v")],
    [("p:  and  m:", "plus and minus", "Ars Magna 1545, fol. 30r"),
     ("R", "square root", "fol. 30r"),
     ("R v: cub:", "cube root of what follows", "fol. 30r"),
     ("aequantur", "are equal", "fol. 30r"),
     ("R m: 15", r"$\sqrt{-15}$", "fol. 66r")],
    [("p.", "plus", "Algebra 1572, p. 293"),
     ("R.c.", "cube root", "p. 169"),
     ("p. di m., m. di m.", r"plus $i$ times, minus $i$ times", "p. 293"),
     (r"$\stackrel{3}{\smile}$", "the cube of the unknown", "p. 293")],
    [(LINES, "is equal to", "Whetstone 1557, sig. Ff1v")],
    [("A, E, I, O, V, Y", "sought magnitudes", "Isagoge 1591, fol. 7r"),
     ("B, G, D", "given magnitudes", "fol. 7r"),
     ("minus, plus", "in words", "fol. 5v"),
     (LINES, "difference, order unknown", "fol. 5v")],
]
ROWS = [r for g in GROUPS for r in g]
assert len(ROWS) == 16
XS = (0.0, 1.42, 3.4)  # the left edges of the three columns, in inches
RIGHT = 5.3
H = 0.185  # the height of a row
CH = 0.072  # a rough width of one character of footnotesize text


def width(s):
    if s == LINES:
        return 0.9
    if s.startswith("$") or "$" in s:
        return CH * (len(s) - 6)  # the math of a cell is short; drop the signs of TeX
    return CH * len(s)


HEAD = ("Sign", "Meaning", "Book, year, place")
for row in ROWS + [HEAD]:
    for k, s in enumerate(row):
        end = XS[k + 1] if k < 2 else RIGHT
        assert XS[k] + width(s) < end - 0.05, (s, XS[k] + width(s), end)

ALT = ("A table of three columns, headed Sign, Meaning and Book, year, place, with sixteen rows in six groups, one "
       "for each book. Flos, edition of 1862, page 234: minuta .xxii., 22 sixtieths. Quesiti 1554, folio 120v: "
       "cubo, cose, numero, cube, things, number. Ars Magna 1545, folio 30r: p: and m:, plus and minus; R, square "
       "root; R v: cub:, cube root of what follows; aequantur, are equal; and folio 66r: R m: 15, the square "
       "root of -15. Algebra 1572: p., plus, page 293; R.c., cube root, page 169; p. di m. and m. di m., plus i "
       "times and minus i times, page 293; a numeral 3 over a small arc, the cube of the unknown, page 293. Whetstone of Witte 1557, signature Ff1v: two long parallel lines, is "
       "equal to. Isagoge 1591: A, E, I, O, V, Y, sought magnitudes, and B, G, D, given magnitudes, folio 7r; minus "
       "and plus in words, and two long parallel lines for a difference whose order is not known, folio 5v.")


@figure("f12-rena-signs", size=(5.3, 3.4), aspect="equal", alt=ALT)
def draw(c):
    n = len(ROWS) + len(GROUPS)  # the rows and a small gap after each group
    top = n * H + 0.1
    for k, s in enumerate(HEAD):
        c.text((XS[k], top), s, pos="right", size="footnotesize", color="accent")
    c.segment((0.0, top - 0.12), (RIGHT, top - 0.12), color="ink", width=style.AXIS)
    y = top - 0.12 - 0.75 * H
    for g, group in enumerate(GROUPS):
        if g:
            c.segment((0.0, y + 0.5 * H), (RIGHT, y + 0.5 * H), color="light", width=style.GRID)
            y -= 0.2 * H
        for row in group:
            for k, s in enumerate(row):
                if s == LINES:
                    for dy in (0.035, -0.035):
                        c.segment((XS[k], y + dy), (XS[k] + 0.9, y + dy), color="ink", width=style.VECTOR)
                else:
                    c.text((XS[k], y), s, pos="right", size="footnotesize")
            y -= H
    c.segment((0.0, y + 0.35 * H), (RIGHT, y + 0.35 * H), color="ink", width=style.AXIS)
    assert y > -0.2
