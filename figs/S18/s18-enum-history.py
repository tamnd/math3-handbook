"""S18, Chapter 6, fig:enum-history (notes.md).

A time line from 1600 to 1900 with Napier 1614, Bernoulli 1683, Euler 1731, 1737, 1748 and Hermite 1873. One unit is
50 years.
"""
from mhb.figlib import FULL, figure

X = lambda year: (year - 1600) / 50
EVENTS = [(1614, "1614 Napier's tables", 0.55, 0.28), (1683, "1683 Bernoulli's question", -0.95, 1.35),
          (1731, "1731 Euler writes $e$", 1.25, 2.4), (1737, r"1737 $e$ is not a fraction", -0.95, 3.05),
          (1748, "1748 the series", 0.55, 3.75), (1873, "1873 Hermite", 0.55, 5.46)]
assert X(1900) == 6 and all(0 <= X(y) <= 6 for y, *_ in EVENTS)


@figure("s18-enum-history", size=(FULL * 0.95, 1.5), aspect="auto", alt="A time line from 1600 to 1900 with six marks: 1614 Napier's tables, 1683 Bernoulli's question, 1731 Euler writes e, 1737 e is not a fraction, 1748 the series, 1873 Hermite.")
def fig(c):
    c.number_line(0, 6, step=1, y=0, labels=False)
    for k in range(7):
        c.label((k, 0), str(1600 + 50 * k), pos="below", size="scriptsize", color="muted")
    for year, words, h, tx in EVENTS:
        c.segment((X(year), 0), (tx, h), color="muted", width=0.4)
        c.point((X(year), 0), color="accent")
        c.text((tx, h), words, pos="above" if h > 0 else "below", size="scriptsize")
