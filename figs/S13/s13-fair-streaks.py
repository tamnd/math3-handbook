"""S13, Chapter 10, fig:fair-streaks. (a) Mai's 40 tosses of a coin, from a fixed seed. (b) Leo's list of 40 results
that he made up. A shaded square is a head and a white square a tail. The longest streak of each list is braced."""

import itertools
import random

from mhb.figlib import FULL, figure, tint

LEO = "HTHHTHTTHTHHTHTTHTHTHHTTHTHTHHTHTTHTHHTH"


def mai():
    r = random.Random(25)
    return "".join("H" if r.random() < 0.5 else "T" for _ in range(40))


def stats(s):
    changes = sum(1 for a, b in zip(s, s[1:]) if a != b)
    runs, i = [], 0
    for k, g in itertools.groupby(s):
        n = len(list(g))
        runs.append((n, i, k))
        i += n
    return changes, max(runs)


def row(c, s, y, name, w=0.125):
    changes, (n, i, k) = stats(s)
    for j, ch in enumerate(s):
        x = 0.2 + j * w
        c.polygon([(x, y), (x + w, y), (x + w, y + w), (x, y + w)],
                  fill=tint("accent", 0.5) if ch == "H" else None, color="ink", width=0.5)
    c.brace((0.2 + (i + n) * w, y - 0.05), (0.2 + i * w, y - 0.05), label=rf"{n}\ \text{{{k}}}", size="scriptsize")
    c.text((0.2, y + w + 0.08), name, pos="above right", size="footnotesize")
    return changes, n


@figure("s13-fair-streaks", size=(FULL, 1.6), alt="Two rows of 40 small squares, shaded for a head and white for a tail. (a) Mai's real tosses: the colours change 20 times, and there are long blocks, the longest 6 tails in a row, marked by a brace. (b) Leo's made-up list: the colours change 30 times, and no block is longer than 2.")
def streaks(c):
    m = mai()
    assert len(m) == len(LEO) == 40 and m.count("H") == LEO.count("H") == 21
    assert row(c, m, 0.9, "(a) Mai's coin: 20 changes") == (20, 6)
    assert row(c, LEO, 0.0, "(b) Leo's made-up list: 30 changes") == (30, 2)
