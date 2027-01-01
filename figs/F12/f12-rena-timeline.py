"""F12, Chapter 7, fig:rena-timeline. The dates in the opened sources of Chapter 7 on one axis, with a break between
1202 and 1510. Above the axis are the events that a source reports: del Ferro's rule about thirty years before 1545
(Cardano 1545, fol. 29v), the year 1534 that Tartaglia's poem gives
(Tartaglia 1554, fol. 120v), the talk in Milan on
25 March 1539 (fol. 120r), the visit to Bologna that Giordani 1876 dates to 1542 (p. 21), the cartelli from 1547 and
the meeting of 10 August 1548 (p. 25). Below the axis are the years of the books: the Liber abaci of 1202
(Boncompagni 1857, p. 1), the Ars Magna of 1545, the Quesiti of 1546 (Giordani 1876) and its reprint of 1554,
Recorde's Whetstone of 1557, Bombelli's Algebra of 1572 and Viete's Isagoge of 1591. The program checks that no
leader line crosses a label and that each label ends inside the text block."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

# (year, text, row); rows > 0 are events above the axis, rows < 0 are books below it.
EVENTS = [
    (1515, "about 1515: del Ferro's rule", 6),
    (1534, "1534: Tartaglia's poem dates his rule", 5),
    (1539, "1539: Cardano and Tartaglia in Milan", 4),
    (1542, "1542: Cardano and Ferrari in Bologna", 3),
    (1547, "1547: the cartelli begin", 2),
    (1548, "1548: Ferrari meets Tartaglia", 1),
]
BOOKS = [
    (1202, "1202: Liber abaci", -1),
    (1545, "1545: Ars Magna", -6),
    (1546, "1546: Quesiti", -5),
    (1554, "1554: Quesiti, reprint", -4),
    (1557, "1557: Whetstone of Witte", -3),
    (1572, "1572: Algebra", -2),
    (1591, "1591: Isagoge", -1),
]
ROW = 0.2          # inches between rows; 1 unit is about 1 inch
CH = 0.068         # a rough width of one character of footnotesize text, in inches
LEFT, BREAK0, BREAK1, X1 = 1195, 0.30, 0.46, 1595


def X(year):
    """The place of a year on the page: 1195 to 1215 at the left, then 1510 to 1595 after the break."""
    if year < 1300:
        return (year - LEFT) * 0.012
    return 0.62 + (year - 1510) * 0.045


for items in (EVENTS, BOOKS):
    right = [it for it in items if it[0] > 1300]
    # Later items have rows nearer the axis, so no leader line meets the label of an earlier item.
    for (y0, t0, r0), (y1, t1, r1) in zip(right, right[1:]):
        assert y0 < y1 and abs(r0) > abs(r1), (t0, t1)
    for y, t, r in items:
        assert X(y) + 0.05 + len(t) * CH < 5.3, t
        assert t.split(":")[0].split()[-1] == str(y)
assert X(1215) < BREAK0 and X(1510) > BREAK1 and X(X1) < 5.3
# The label of 1202 ends before the first leader on its side of the axis.
assert X(1202) + len(BOOKS[0][1]) * CH < X(1545)

ALT = ("A horizontal time axis with a break after 1202. Above it, on stepped leader lines, six events: about 1515 "
       "del Ferro's rule, 1534 Tartaglia's poem dates his rule, 1539 Cardano and Tartaglia in Milan, 1542 Cardano and "
       "Ferrari in Bologna, 1547 the cartelli begin, 1548 Ferrari meets Tartaglia. Below it, seven books: 1202 Liber "
       "abaci, 1545 Ars Magna, 1546 Quesiti, 1554 Quesiti reprint, 1557 Whetstone of Witte, 1572 Algebra, 1591 "
       "Isagoge.")


@figure("f12-rena-timeline", size=(5.3, 2.8), aspect="equal", alt=ALT)
def draw(c):
    c.segment((X(LEFT), 0), (BREAK0, 0), color="ink", width=style.AXIS)
    c.segment((BREAK1, 0), (X(X1), 0), color="ink", width=style.AXIS, arrow="->")
    for b in (BREAK0, BREAK1):
        c.segment((b - 0.03, -0.06), (b + 0.03, 0.06), color="ink", width=style.AXIS)
    for y, text, r in EVENTS + BOOKS:
        h = r * ROW
        col = "accent" if r > 0 else "ink"
        c.segment((X(y), 0), (X(y), h), color="muted", width=style.CONSTR)
        c.point((X(y), 0), color=col, r=1.5)
        c.text((X(y), h), text, pos="right", size="footnotesize", gap=1.5, color=col)
