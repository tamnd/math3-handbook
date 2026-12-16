"""F3, Chapter 7, fig:cho-szpilrajn. A partial order on six points and a linear extension.

The poset is the set of the divisors of 12 under divisibility. The program computes a linear extension by the rule of
alg:cho-linear-extension: list the least point with no smaller point left. It checks that the list contains the order,
and counts the extensions by brute force: there are 5.
"""

from itertools import permutations

from mhb.figlib import FULL, figure

D = [1, 2, 3, 4, 6, 12]
LESS = [(a, b) for a in D for b in D if a != b and b % a == 0]
POS = {1: (0.6, 0.0), 2: (0.0, 0.8), 3: (1.2, 0.8), 4: (0.0, 1.6), 6: (1.2, 1.6), 12: (0.6, 2.4)}

left, ext = list(D), []
while left:
    x = min(x for x in left if not any((y, x) in LESS for y in left))
    ext.append(x)
    left.remove(x)
assert all(ext.index(a) < ext.index(b) for a, b in LESS)
assert sum(all(p.index(a) < p.index(b) for a, b in LESS) for p in permutations(D)) == 5
COVERS = [(a, b) for a, b in LESS if not any((a, m) in LESS and (m, b) in LESS for m in D)]

ALT = ("On the left, the Hasse diagram of the divisors of 12: 1 at the bottom, 2 and 3 above it, 4 above 2, 6 above 2 "
       "and 3, and 12 at the top. An arrow leads to a vertical list on the right, 1, 2, 3, 4, 6, 12 from bottom to "
       "top: a total order that contains the divisibility order.")


@figure("f3-cho-szpilrajn", size=(FULL * 0.55, 2.8), alt=ALT)
def szpilrajn(c):
    for a, b in COVERS:
        c.polyline([POS[a], POS[b]], color="muted", width=0.5)
    for d in D:
        c.point(POS[d], r=1.6)
        c.label(POS[d], str(d), pos="left" if POS[d][0] < 0.6 else "right", size="scriptsize")
    c.arrow((2.0, 1.2), (2.8, 1.2), width=0.5)
    for i, d in enumerate(ext):
        p = (3.4, 0.48 * i)
        c.point(p, r=1.6, color="accent")
        c.label(p, str(d), pos="right", size="scriptsize")
        if i:
            c.polyline([(3.4, 0.48 * (i - 1)), p], color="accent", width=0.6)
