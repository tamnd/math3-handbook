"""D14, Chapter 12, fig:inap-gap. A gap goes from a language to MAX-3SAT, independent set and vertex cover."""

from mhb.figlib import FULL, figure, tint

EPS = 0.24          # drawn much larger than the constant of the text
YES, NO, REST = 1.0, 1 - EPS, 3.0
# vertex cover: 3m vertices, so the values are 3m minus the size of the independent set
assert abs((REST - YES) - 2) < 1e-12 and abs((REST - NO) - (2 + EPS)) < 1e-12

ALT = ("Four parts from left to right, joined by arrows. First a box for all words, divided into an upper part, x in "
       "A, and a lower part, x not in A. Then a vertical line for MAX-3SAT with a large point at its top, at the "
       "height m, and a grey bar from 0 up to one minus epsilon zero times m. The part between them is empty. The "
       "line for independent set looks the same. On the line for vertex cover the large point is at 2m, below the "
       "grey bar, which goes from two plus epsilon zero times m up to 3m. Coloured arrows join the yes instances and "
       "grey arrows the no instances. The last two arrows cross.")

S = 3.0             # height of m on the first two lines
V = 1.0             # height of m on the line for vertex cover


@figure("d14-inap-gap", size=(FULL, 2.3), alt=ALT)
def gap(c):
    c.polygon([(0, 1.9), (1.7, 1.9), (1.7, 3.4), (0, 3.4)], width=0.8, fill=tint("accent", 0.85))
    c.polygon([(0, 0), (1.7, 0), (1.7, 1.9), (0, 1.9)], width=0.8, fill=tint("ink", 0.9))
    c.label((0.85, 2.65), r"x \in A", pos="center", size="small")
    c.label((0.85, 0.95), r"x \notin A", pos="center", size="small")
    xs = [4.3, 8.0, 11.7]
    for x, name in zip(xs, (r"\text{MAX-3SAT}", r"\text{independent set}", r"\text{vertex cover}")):
        c.segment((x, 0), (x, 3.3), color="muted", width=0.7)
        c.label((x, 0), name, pos="below", size="small", gap=6)
        c.tick((x, 0), (1, 0))
        c.label((x, 0), "0", pos="left", size="footnotesize", gap=3)
    yes = [S, S, 2 * V]
    no = [(0.0, S * NO), (0.0, S * NO), ((2 + EPS) * V + 0.1, 3 * V)]
    words = [("m", r"(1 - \varepsilon_0) m"), ("m", r"(1 - \varepsilon_0) m"), ("2m", r"(2 + \varepsilon_0) m")]
    for x, y, (lo, hi), (a, b), turned in zip(xs, yes, no, words, (False, False, True)):
        c.polygon([(x - 0.09, lo), (x + 0.09, lo), (x + 0.09, hi), (x - 0.09, hi)], color=None, fill=tint("ink", 0.55))
        c.label((x + 0.09, y), a, pos="right", size="footnotesize", color="accent", gap=4)
        c.label((x + 0.09, lo if turned else hi), b, pos="right", size="footnotesize", gap=4)
    c.tick((xs[2], 3 * V), (1, 0))
    c.label((xs[2] + 0.09, 3 * V + 0.12), "3m", pos="right", size="footnotesize", gap=4)
    middle = [(lo + hi) / 2 for lo, hi in no]
    starts = [(1.75, 2.65), (xs[0] + 0.75, yes[0]), (xs[1] + 0.75, yes[1])]
    lows = [(1.75, 0.95), (xs[0] + 0.25, 1.0), (xs[1] + 0.25, 1.0)]
    for k, x in enumerate(xs):
        c.arrow(starts[k], (x - 0.22, yes[k]), color="accent", width=1.1)
        c.arrow(lows[k], (x - 0.22, middle[k] if k == 2 else 1.0), color="muted", width=1.1)
    for x, y in zip(xs, yes):
        c.point((x, y), color="accent", r=3.4)
