"""T2, Chapter 4, fig:ramk-opening. The primes below 100 prime to 20, by residue modulo 20 and by x^2 = -5 modulo p.

The program looks for a solution of x^2 = -5 modulo each prime by trial. It checks that the answer depends only on the
residue modulo 20, that it is yes exactly for 1, 3, 7 and 9, and that all eight columns carry a prime.
"""

from mhb.figlib import FULL, figure

PRIMES = [p for p in range(3, 100) if p != 5 and all(p % q for q in range(2, p))]
ROOT = {p: any((x * x + 5) % p == 0 for x in range(p)) for p in PRIMES}
CLASSES = [1, 3, 7, 9, 11, 13, 17, 19]
assert {p % 20 for p in PRIMES} == set(CLASSES)
assert all(ROOT[p] == (p % 20 in (1, 3, 7, 9)) for p in PRIMES)
assert len(PRIMES) == 23

ALT = ("Eight columns for the residues 1, 3, 7, 9, 11, 13, 17 and 19 modulo 20, with the primes below 100 at their "
       "heights. All points in the columns 1, 3, 7 and 9 are filled, and all points in the other four are hollow.")


@figure("t2-ramk-opening", size=(FULL, 2.7), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.9, 7.9, -17, 104)
    c.segment((-0.5, 0), (-0.5, 101), width=0.5)
    for y in range(0, 101, 20):
        c.tick((-0.5, y), (1, 0), length=3)
        c.label((-0.55, y), str(y), pos="left", size="footnotesize")
    for k, r in enumerate(CLASSES):
        c.segment((k, 0), (k, 101), color="light", width=0.6)
        c.label((k, -3), str(r), pos="below", size="footnotesize")
        for p in PRIMES:
            if p % 20 == r:
                c.point((k, p), str(p), pos="right", color="accent", hollow=not ROOT[p], r=2.6, size="footnotesize")
    c.label((3.5, -11), r"p \bmod 20", pos="below", size="footnotesize")
