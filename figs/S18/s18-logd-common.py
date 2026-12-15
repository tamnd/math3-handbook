"""S18, Chapter 7, fig:logd-common (03-logd-common-natural.md).

A scale of common logarithms: each y at the distance log y. 1, 10, 100, 1000 at 0, 1, 2, 3, and the numbers
2..9 times each power crowd towards the right of each step.
"""
import math

from mhb.figlib import FULL, figure

assert abs(math.log10(2) - 0.301) < 5e-4 and abs(math.log10(3) - 0.477) < 5e-4
MARKS = [m * 10 ** k for k in range(3) for m in range(1, 10)] + [1000]
assert len(MARKS) == 28 and MARKS[-1] == 1000
LABELED = {1, 2, 3, 5, 10, 20, 50, 100, 200, 500, 1000}


@figure("s18-logd-common", size=(FULL, 0.9), aspect="auto", alt="A horizontal scale from 0 to 3. Long marks at 0, 1, 2 and 3 carry the numbers 1, 10, 100 and 1000. Between them, shorter marks for 2, 3, up to 9 times each power crowd closer together towards the right end of each step. Labels 2, 5, 20, 50, 200 and 500 stand at their marks. Under the scale, the distances 0, 1, 2, 3 and log 2 = 0.301 are shown.")
def fig(c):
    c.path([(0, 0), (3, 0)], color="ink", width=0.6)
    for n in MARKS:
        x = math.log10(n)
        big = abs(x - round(x)) < 1e-12
        c.tick((x, 0), length=6 if big else 3.5, color="ink" if big else "muted")
        if n in LABELED:
            c.label((x, 0), f"{n:g}", pos="above", size="footnotesize" if big else "scriptsize",
                    color="ink" if big else "muted", gap=3.5)
    for k in range(4):
        c.label((k, 0), str(k), pos="below", size="scriptsize", color="accent", gap=3.5)
    c.label((math.log10(2), 0), "0.301", pos="below", size="scriptsize", color="accent", gap=3.5)
    c.view(-0.15, 3.15, -0.5, 0.5)
