"""A4, Chapter 4, fig:ufd-chain. An ascending chain of principal ideals of Z that stops.

The chain (360) < (120) < (40) < (20) < (10) < (5) < (1) divides the generator by one prime at each step, so it has
six steps, one for each prime factor of 360 = 2^3 3^2 5. Under each ideal are its positive elements up to 360 as
ticks on a line, so each row has more ticks than the one above it. The program checks that each generator divides the
one before it, with a prime quotient, and counts the ticks.
"""

from mhb.figlib import FULL, figure, style

GENS = [360, 120, 40, 20, 10, 5, 1]
for g, h in zip(GENS, GENS[1:]):
    assert g % h == 0 and g // h in (2, 3, 5)
QUOTS = [g // h for g, h in zip(GENS, GENS[1:])]
assert QUOTS == [3, 3, 2, 2, 2, 5] and sorted(QUOTS) == [2, 2, 2, 3, 3, 5]
COUNTS = [360 // g for g in GENS]
assert COUNTS == [1, 3, 9, 18, 36, 72, 360]

ALT = ("Seven rows, one for each ideal (360), (120), (40), (20), (10), (5) and (1) of the integers, from top to "
       "bottom. Each row is a line from 0 to 360 with a tick at each positive multiple of the generator. The top "
       "row has one tick, and the rows below have 3, 9, 18, 36, 72 and 360 ticks, the last row being solid. Between "
       "the rows are the primes 3, 3, 2, 2, 2 and 5 by which the generator is divided.")


@figure("a4-ufd-chain", size=(FULL, 2.6), aspect="auto", alt=ALT)
def chain(c):
    W = 9.0
    for k, g in enumerate(GENS):
        y = -0.7 * k
        c.label((-0.3, y), f"({g})", pos="left", size="footnotesize")
        c.segment((0, y), (W, y), color="muted", width=style.CTRL)
        for m in range(g, 361, g):
            x = W * m / 360
            c.segment((x, y - 0.12), (x, y + 0.12), color="accent", width=0.4 if g < 5 else style.CTRL)
        if k + 1 < len(GENS):
            c.label((W + 0.25, y - 0.35), rf"\div {QUOTS[k]}", pos="right", size="scriptsize", color="muted")
    c.label((0, 0.25), "0", pos="above", size="scriptsize", color="muted")
    c.label((W, 0.25), "360", pos="above", size="scriptsize", color="muted")
