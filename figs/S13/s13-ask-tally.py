"""S13, Chapter 1, fig:ask-tally. The favourite fruits of 25 pupils: the tally chart and the frequency table."""

from mhb.figlib import figure
from _s13 import table

FRUIT = [("apple", 7), ("banana", 5), ("mango", 9), ("orange", 4)]


def tally(c, x, y, n, w=0.07, h=0.22):
    """n tally marks starting at (x, y): groups of four strokes with a fifth stroke across them."""
    k = 0
    while n > 0:
        g = min(n, 5)
        for i in range(min(g, 4)):
            c.path([(x + k + i * w, y - h / 2), (x + k + i * w, y + h / 2)], color="ink", width=0.8)
        if g == 5:
            c.path([(x + k - w * 0.6, y - h / 2.6), (x + k + 3.6 * w, y + h / 2.6)], color="ink", width=0.8)
        n -= g
        k += 5 * w + 0.12


@figure("s13-ask-tally", size=(4.8, 1.9), alt="Left: a tally chart with tally marks in groups of five: apple 7, banana 5, mango 9, orange 4. Right: the same counts as a frequency table, with a last row: total 25.")
def tallies(c):
    assert sum(n for _, n in FRUIT) == 25
    centre = table(c, [[r"\text{fruit}", r"\text{tally}"]] + [[r"\text{" + f + "}", ""] for f, _ in FRUIT],
                   cw=1.3, rh=0.33, first=1.1, size="footnotesize", top=True)
    for i, (_, n) in enumerate(FRUIT):
        x, y = centre(i + 1, 1)
        tally(c, x - 0.5, y, n)
    table(c, [[r"\text{fruit}", r"\text{frequency}"]] + [[r"\text{" + f + "}", str(n)] for f, n in FRUIT]
          + [[r"\text{total}", "25"]], at=(2.85, 0.0), cw=1.0, rh=0.33, first=1.0, size="footnotesize", top=True)
