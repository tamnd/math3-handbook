"""S18, Chapter 11, fig:lsc-orders (01-lsc-orders.md).

The order of magnitude on a logarithmic scale from 100 to 10000. The cuts at 316 and 3162 (log = 2.5 and 3.5) are
halfway between the powers in the logarithm. 450, 2500 round to 1000, and 4000 rounds to 10000.
"""
import math

from mhb.figlib import FULL, figure

order = lambda x: math.floor(math.log10(x) + 0.5)
assert [order(x) for x in (450, 2500, 4000)] == [3, 3, 4]
assert order(316) == 2 and order(317) == 3 and order(3162) == 3 and order(3163) == 4
L = math.log10


@figure("s18-lsc-orders", size=(FULL, 1.05), aspect="auto", alt="A logarithmic scale from 100 to 10000. Dashed cuts stand at 316 and at 3162. A shaded band between the cuts holds the numbers of order 3, around 1000. The numbers 450 and 2500 lie in the band and have arrows to 1000; the number 4000 lies past the cut and has an arrow to 10000.")
def fig(c):
    c.region([(2.5, -0.05), (3.5, -0.05), (3.5, 0.75), (2.5, 0.75)], color="accent", k=0.88)
    c.path([(2, 0), (4, 0)], color="ink", width=0.6)
    for v in (100, 1000, 10000):
        c.tick((L(v), 0), length=5)
        c.label((L(v), 0), f"{v}", pos="below", size="scriptsize", gap=3)
    for v in (316, 3162):
        c.segment((L(v), -0.05), (L(v), 0.75), color="muted", dash="dashed", width=0.5)
        c.label((L(v), 0), f"{v}", pos="below", size="scriptsize", color="muted", gap=3)
    for v, y in ((450, 0.5), (2500, 0.5), (4000, 0.5)):
        c.point((L(v), 0), color="accent")
        c.label((L(v), 0), f"{v}", pos="above", size="scriptsize", color="accent", gap=2)
        t = 10 ** order(v)
        c.arrow((L(v), 0.32), (L(t), 0.32 if v != 4000 else 0.32), color="muted", width=0.5)
    c.text((3, 0.75), "order 3", pos="above", size="scriptsize", color="accent")
    c.view(1.9, 4.1, -0.4, 1.0)
