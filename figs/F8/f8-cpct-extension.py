"""F8, Chapter 2, fig:cpct-extension. The divisors of 12 and two linear orders that extend divisibility.

The program finds all linear orders on the divisors that extend divisibility. There are 5, and the two orders in the
picture are among them. The lines of the left picture are the pairs with a prime quotient.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

D = [n for n in range(1, 13) if 12 % n == 0]
EXT = [p for p in permutations(D) if all(p.index(a) < p.index(b) for a in D for b in D if a != b and b % a == 0)]
LEFT, RIGHT = (1, 2, 3, 4, 6, 12), (1, 3, 2, 6, 4, 12)
assert D == [1, 2, 3, 4, 6, 12] and len(EXT) == 5 and LEFT in EXT and RIGHT in EXT
COVER = [(a, b) for a in D for b in D if b % a == 0 and b // a in (2, 3)]
AT = {1: (1.0, 0.0), 2: (0.3, 1.25), 3: (1.7, 1.25), 4: (-0.4, 2.5), 6: (1.0, 2.5), 12: (0.3, 3.75)}
assert len(COVER) == 7 and all(AT[a][1] < AT[b][1] for a, b in COVER)

ALT = ("Left: the numbers 1, 2, 3, 4, 6, 12 with lines from 1 up to 2 and 3, from 2 up to 4 and 6, from 3 up to 6, and "
       "from 4 and 6 up to 12. Right: two vertical chains. From the bottom, the first is 1, 2, 3, 4, 6, 12, and the "
       "second is 1, 3, 2, 6, 4, 12.")


@figure("f8-cpct-extension", size=(FULL * 0.95, 2.1), alt=ALT)
def extension(c):
    for a, b in COVER:
        c.segment(AT[a], AT[b], color="ink", width=0.7)
    for n, p in AT.items():
        c.point(p, r=2.2)
        c.label(p, str(n), pos="left" if n in (2, 4, 12, 1) else "right", size="small", gap=5)
    for x, order in ((5.0, LEFT), (8.0, RIGHT)):
        for i, n in enumerate(order):
            p = (x, 0.75 * i)
            if i:
                c.segment((x, 0.75 * (i - 1)), p, color="ink", width=0.7)
        for i, n in enumerate(order):
            moved = order == RIGHT and n != LEFT[i]
            c.point((x, 0.75 * i), r=2.2, color="accent" if moved else "ink")
            c.label((x, 0.75 * i), str(n), pos="right", size="small", gap=5, color="accent" if moved else "ink")
