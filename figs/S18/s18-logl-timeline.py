"""S18, Chapter 8, fig:logl-timeline (notes.md).

A time line from 1610 to 1635 (one unit is 5 years), a break, and the 1970s: Napier 1614, Briggs's visits
1615 and 1616, Gunter 1620, Briggs 1624, Vlacq 1628, the first slide rules about 1630, calculators in the 1970s.
"""
from mhb.figlib import FULL, figure

X = lambda year: (year - 1610) / 5
EVENTS = [(1614, "1614 Napier's table", 0.55), (1615.5, "1615, 1616 Briggs visits Napier", -0.55),
          (1620, "1620 Gunter's scale", 1.15), (1624, "1624 Arithmetica logarithmica", -1.15),
          (1628, "1628 Vlacq's full table", 0.55), (1630, "about 1630 slide rules", -0.55)]
assert all(0 <= X(y) <= 5 for y, *_ in EVENTS)
LATE = 6.3


@figure("s18-logl-timeline", size=(FULL * 0.95, 1.55), aspect="auto", alt="A time line from 1610 to 1635 with marks: 1614 Napier's table, 1615 and 1616 Briggs visits Napier, 1620 Gunter's scale, 1624 Arithmetica logarithmica, 1628 Vlacq's full table, about 1630 slide rules. After a break, a mark for the 1970s: calculators replace tables and slide rules.")
def fig(c):
    c.segment((-0.2, 0), (5.3, 0), width=0.7)
    c.segment((5.55, 0), (6.9, 0), width=0.7)
    for dx in (5.3, 5.55):
        c.segment((dx - 0.05, -0.12), (dx + 0.05, 0.12), width=0.7)
    for k in range(6):
        c.tick((k, 0))
        if k in (0, 2, 5):
            c.label((k, 0), str(1610 + 5 * k), pos="below", size="scriptsize", color="muted")
    c.tick((LATE, 0))
    c.label((LATE, 0), "1970s", pos="below", size="scriptsize", color="muted", math=False)
    for year, words, h in EVENTS:
        c.segment((X(year), 0), (X(year), h), color="muted", width=0.4)
        c.point((X(year), 0), color="accent")
        c.text((X(year), h), words, pos="above" if h > 0 else "below", size="scriptsize")
    c.segment((LATE, 0), (LATE, 0.55), color="muted", width=0.4)
    c.point((LATE, 0), color="accent")
    c.text((LATE, 0.55), "calculators", pos="above", size="scriptsize")
