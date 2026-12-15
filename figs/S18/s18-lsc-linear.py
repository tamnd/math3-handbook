"""S18, Chapter 11, fig:lsc-linear (01-lsc-orders.md).

Six lengths in metres on two scales. (a) A linear scale from 0 to 1.3 * 10^7 m: all but the Earth sit at 0.
(b) A logarithmic scale: each length x at log x, from -6 to 8.
"""
import math

from mhb.figlib import FULL, figure

THINGS = [("bacterium", 2e-6), ("ant", 3e-3), ("person", 1.7), ("Eiffel Tower", 330), ("Everest", 8849),
          ("Earth", 1.27e7)]
LOGS = [math.log10(x) for _, x in THINGS]
assert all(a < b for a, b in zip(LOGS, LOGS[1:]))
assert round(LOGS[0], 1) == -5.7 and round(LOGS[-1], 1) == 7.1
assert THINGS[4][1] / THINGS[5][1] < 1e-3  # on (a) Everest is less than 0.001 of the way to the Earth


@figure("s18-lsc-linear", size=(FULL, 1.7), panels=2, cols=1, share=False, aspect="auto", alt="Two scales. On the upper, linear scale from 0 to 13 million metres, five dots crowd at 0 and only the Earth stands at 12.7 million metres. On the lower, logarithmic scale from 10 to the minus 6 to 10 to the 8 metres, the six dots spread out: bacterium, ant, person, Eiffel Tower, Everest and Earth.")
def fig(a, b):
    a.path([(0, 0), (13, 0)], color="ink", width=0.6)
    for k in range(0, 14, 2):
        a.tick((k, 0), length=4)
        a.label((k, 0), f"{k}" if k else "0", pos="below", size="scriptsize", gap=3)
    for _, x in THINGS[:-1]:
        a.point((x / 1e6, 0), color="accent")
    a.text((0.15, 0.15), "five things", pos="above right", size="scriptsize", color="accent")
    a.point((12.7, 0), color="accent")
    a.text((12.7, 0.15), "Earth", pos="above", size="scriptsize", color="accent")
    a.text((13.3, 0), "millions of m", pos="right", size="scriptsize", color="muted")
    a.view(-0.5, 15.5, -0.5, 0.6)
    a.caption = "a linear scale"
    b.path([(-6, 0), (8, 0)], color="ink", width=0.6)
    for k in range(-6, 9, 2):
        b.tick((k, 0), length=4)
        b.label((k, 0), f"10^{{{k}}}", pos="below", size="scriptsize", gap=3)
    for k in range(-5, 9, 2):
        b.tick((k, 0), length=2.5)
    for i, ((name, _), lx) in enumerate(zip(THINGS, LOGS)):
        b.point((lx, 0), color="accent")
        b.text((lx, 0.15), name, pos="above", size="scriptsize", color="accent")
    b.text((8.3, 0), "m", pos="right", size="scriptsize", color="muted")
    b.view(-6.5, 9.4, -0.5, 0.6)
    b.caption = "a logarithmic scale"
