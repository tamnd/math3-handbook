"""F12, Chapter 8, fig:ancl-timeline. The dates of Sections 8.6 to 8.9 on one axis. Above the axis are the events
that a source reports: Barrow sends De analysi to Collins in July 1669 (the report of the committee, Commercium
epistolicum 1712, p. 121), Gregory's letter to Collins of 15 February 1670/1 (p. 25), Newton's letter of
10 December 1672 on tangents (pp. 48 and 121), and Newton's two letters for Leibniz of 13 June and 24 October 1676
(pp. 49 and 67). Below the axis are the years of the printed sources: Leibniz's Nova methodus in the Acta
Eruditorum of October 1684 (p. 467) and the Commercium epistolicum of 1712. The program checks that no leader line
crosses a label and that each label lies inside the text block."""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from mhb.figlib import figure, style  # noqa: E402

# (year, text, row, side); rows > 0 are events above the axis, rows < 0 are printed sources below it.
EVENTS = [
    (1669, "1669: Barrow sends De analysi to Collins", 4, "right"),
    (1671, "1671: Gregory's series in a letter to Collins", 3, "right"),
    (1672, "1672: Newton's letter on tangents", 2, "right"),
    (1676, "1676: Newton's letters of 13 June and 24 October", 1, "right"),
]
BOOKS = [
    (1684, "1684: Nova methodus", -1, "right"),
    (1712, "1712: Commercium epistolicum", -2, "left"),
]
ROW = 0.2          # inches between rows; 1 unit is 1 inch
CH = 0.068         # a rough width of one character of footnotesize text, in inches
Y0, Y1 = 1666, 1715
WIDTH = 5.3


def X(year):
    return 0.1 + (year - Y0) * 0.095


def span(year, text, side):
    """The horizontal extent of a label, from the leader line at X(year)."""
    w = 0.05 + len(text) * CH
    return (X(year), X(year) + w) if side == "right" else (X(year) - w, X(year))


for items in (EVENTS, BOOKS):
    for y, t, r, side in items:
        a, b = span(y, t, side)
        assert 0 <= a and b < WIDTH, t
        assert t.split(":")[0] == str(y)
        # No other leader line on the same side of the axis reaches this row inside the label.
        for y2, t2, r2, _ in items:
            if y2 != y and a < X(y2) < b:
                assert abs(r2) < abs(r), (t, t2)
assert X(Y1) < WIDTH

ALT = ("A horizontal time axis from about 1666 to 1715. Above it, on stepped leader lines, four events: 1669 Barrow "
       "sends De analysi to Collins, 1671 Gregory's series in a letter to Collins, 1672 Newton's letter on tangents, "
       "and 1676 Newton's letters of 13 June and 24 October. Below it, two printed sources: 1684 Nova methodus, and "
       "far to the right 1712 Commercium epistolicum.")


@figure("f12-ancl-timeline", size=(5.3, 1.6), aspect="equal", alt=ALT)
def draw(c):
    c.segment((X(Y0), 0), (X(Y1), 0), color="ink", width=style.AXIS, arrow="->")
    for y, text, r, side in EVENTS + BOOKS:
        h = r * ROW
        col = "accent" if r > 0 else "ink"
        c.segment((X(y), 0), (X(y), h), color="muted", width=style.CONSTR)
        c.point((X(y), 0), color=col, r=1.5)
        c.text((X(y), h), text, pos=side, size="footnotesize", gap=1.5, color=col)
