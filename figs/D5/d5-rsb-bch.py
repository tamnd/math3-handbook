"""D5, Chapter 7, fig:rsb-bch. The defining sets of the binary BCH codes of length 15 for delta = 3, 5, 7.

The program closes the run 1, ..., delta - 1 under doubling modulo 15 and checks the sizes 4, 8 and 10.
"""

from math import cos, pi, sin

from mhb.figlib import FULL, figure

N = 15


def close(run):
    t = set()
    for s in run:
        while s not in t:
            t.add(s)
            s = 2 * s % N
    return t


SETS = {d: close(range(1, d)) for d in (3, 5, 7)}
assert [len(t) for t in SETS.values()] == [4, 8, 10]

ALT = "Three circles with 15 positions, 0 to 14, clockwise from the top. " + " ".join(
    f"For delta = {d} the points {', '.join(map(str, sorted(t)))} are filled, and an arc outside runs from 1 to {d - 1}."
    for d, t in SETS.items())


@figure("d5-rsb-bch", size=(FULL, 2.1), alt=ALT)
def draw(c):
    for k, (d, t) in enumerate(SETS.items()):
        def at(i, r=1.0, x=3.15 * k):
            a = pi / 2 - 2 * pi * i / N
            return x + r * cos(a), r * sin(a)

        c.circle((3.15 * k, 0), 1, color="light", width=0.7)
        steps = [0.75 + (d - 1.5) * j / 60 for j in range(61)]
        c.path([at(s, 1.44) for s in steps], color="accent", width=1.6)
        for i in range(N):
            on = i in t
            c.point(at(i), color="accent" if on else "ink", r=2.7, hollow=not on)
            c.label(at(i, 1.24), str(i), pos="center", size="scriptsize", gap=0)
        c.label((3.15 * k, 0.18), rf"\delta = {d}", pos="center", size="footnotesize", gap=0)
        c.label((3.15 * k, -0.2), rf"k = {N - len(t)}", pos="center", size="footnotesize", gap=0)
