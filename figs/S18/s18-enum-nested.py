"""S18, Chapter 6, fig:enum-nested (02-enum-limit.md).

The intervals [a_n, b_n] with a_n = (1 + 1/n)^n and b_n = (1 + 1/n)^(n + 1), for n = 1, 2, 3, 5, 10, 30, 100, one
under the other, with a dashed vertical line at e.
"""
import math

from mhb.figlib import FULL, figure

NS = [1, 2, 3, 5, 10, 30, 100]
iv = {n: ((1 + 1 / n) ** n, (1 + 1 / n) ** (n + 1)) for n in NS}
assert iv[1] == (2.0, 4.0) and round(iv[2][1], 3) == 3.375
assert all(iv[p][0] <= iv[q][0] and iv[q][1] <= iv[p][1] for p, q in zip(NS, NS[1:]))
assert all(a < math.e < b for a, b in iv.values())
DY = 0.42


@figure("s18-enum-nested", size=(FULL * 0.9, 2.3), aspect="auto", alt="Seven horizontal intervals stacked from top to bottom for n = 1, 2, 3, 5, 10, 30 and 100. The top one runs from 2 to 4, the next from 2.25 to 3.375, and each one is shorter and lies inside the one above. A dashed vertical line at 2.718 passes through all of them.")
def fig(c):
    y0 = -DY * len(NS)
    c.number_line(2, 4, step=0.5, y=y0, size="footnotesize")
    c.segment((math.e, 0.25), (math.e, y0), color="muted", dash="dashed")
    c.label((math.e, 0.25), r"e", pos="above", color="muted", size="footnotesize")
    for i, n in enumerate(NS):
        y = -DY * i
        a, b = iv[n]
        c.segment((a, y), (b, y), color="accent", width=1.6)
        c.tick((a, y), (0, 1), length=4, color="accent")
        c.tick((b, y), (0, 1), length=4, color="accent")
        c.label((1.95, y), f"n = {n}", pos="left", size="scriptsize")
