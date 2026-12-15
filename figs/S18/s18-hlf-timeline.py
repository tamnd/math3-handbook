"""S18, Chapter 10, fig:hlf-timeline (notes.md).

A time line from 1450 to 2000 (one unit is 50 years): Pacioli 1494, Malthus 1798, Rutherford 1900, Arnold and Libby
1949, the Cambridge half-life 1962. Labels alternate above and below.
"""
from mhb.figlib import FULL, figure

X = lambda year: (year - 1450) / 50
EVENTS = [(1494, "1494 Pacioli: the rule of 72", 0.55, "above"), (1798, "1798 Malthus: population doubles", 1.15, "above"),
          (1900, "1900 Rutherford: half-life of thorium gas", 0.55, "above"),
          (1949, "1949 first carbon dates", -0.55, "below left"), (1962, "1962 half-life 5730 years", -1.15, "below")]
assert all(0 <= X(y) <= 11 for y, *_ in EVENTS)


@figure("s18-hlf-timeline", size=(FULL * 0.95, 1.55), aspect="auto", alt="A time line from 1450 to 2000 with marks: 1494 Pacioli, the rule of 72; 1798 Malthus, population doubles; 1900 Rutherford, half-life of thorium gas; 1949 first carbon dates; 1962 half-life 5730 years.")
def fig(c):
    c.segment((-0.2, 0), (11.2, 0), width=0.7)
    for k in range(12):
        c.tick((k, 0))
        if k % 2 == 1:
            c.label((k, 0), str(1450 + 50 * k), pos="below", size="scriptsize", color="muted")
    for year, words, h, pos in EVENTS:
        c.segment((X(year), 0), (X(year), h), color="muted", width=0.4)
        c.point((X(year), 0), color="accent")
        c.text((X(year), h), words, pos=pos, size="scriptsize")
