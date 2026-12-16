"""A4, Chapter 8, fig:modh-exact. The short exact sequence 0 -> Z -> Z -> Z/3 -> 0.

Top row: the integers n = -2, ..., 2, placed above 3n. Middle row: the integers -6, ..., 6, with the multiples of 3
marked. A vertical arrow takes each n of the top row to 3n. Bottom row: the three classes of Z/3, and a thin line from
each integer of the middle row to its class. The program checks exactness: the map n -> 3n is injective, reduction
modulo 3 is onto, and the image of the first map is the set of integers that the second sends to 0.
"""

from mhb.figlib import figure

TOP = range(-2, 3)
MID = range(-6, 7)
IMAGE = {3 * n for n in TOP}
assert len(IMAGE) == len(TOP)
assert {m % 3 for m in MID} == {0, 1, 2}
assert IMAGE == {m for m in MID if m % 3 == 0}
CLASS_X = {0: -2.0, 1: 0.0, 2: 2.0}
S = 0.42         # the space between two integers in the middle row
Y = [1.3, 0.0, -1.3]

ALT = ("Three rows. Top: five dots for the integers -2 to 2, spread out. Middle: thirteen dots for the integers -6 to "
       "6, with the multiples of 3 drawn large. A vertical arrow goes from each top dot n down to 3n. Bottom: three "
       "dots for the classes 0, 1 and 2 of Z/3. Thin lines join each middle dot to its class, and the lines from the "
       "multiples of 3 all reach the class 0.")


@figure("a4-modh-exact", size=(4.5, 2.4), alt=ALT)
def exact(c):
    for n in TOP:
        c.point((3 * n * S, Y[0]), r=2.2)
        c.label((3 * n * S, Y[0]), str(n), pos="above", size="footnotesize", gap=3)
        c.arrow((3 * n * S, Y[0] - 0.1), (3 * n * S, Y[1] + 0.14), color="accent", width=0.6)
    for m in MID:
        big = m % 3 == 0
        c.point((m * S, Y[1]), color="accent" if big else "ink", r=2.4 if big else 1.5)
        c.segment((m * S, Y[1] - 0.06), (CLASS_X[m % 3], Y[2] + 0.1), color="accent" if big else "muted",
                  width=0.5 if big else 0.3)
    for m in (-6, -3, 0, 3, 6):
        c.label((m * S, Y[1]), str(m), pos="above left", size="scriptsize", gap=2)
    for k, x in CLASS_X.items():
        c.point((x, Y[2]), r=2.4, color="accent" if k == 0 else "ink")
        c.label((x, Y[2]), r"\bar{%d}" % k, pos="below", size="footnotesize", gap=3)
    x0 = -6 * S - 0.5
    c.label((x0, Y[0]), r"\mathbb{Z}", pos="left", size="footnotesize")
    c.label((x0, Y[1]), r"\mathbb{Z}", pos="left", size="footnotesize")
    c.label((x0, Y[2]), r"\mathbb{Z}/3", pos="left", size="footnotesize")
    c.label((x0, (Y[0] + Y[1]) / 2), r"\cdot 3", pos="left", size="scriptsize", color="muted")
    c.text((x0, (Y[1] + Y[2]) / 2), "mod 3", pos="left", size="scriptsize", color="muted")
