"""A10, Chapter 9, fig:dbcx-two-rows. The page E^2 for k[x] -> k[x]/(x^2) and A = B = k.

The program checks that each d^2 keeps the internal degree, and that the classes that stay are those over k[x].
"""

from mhb.figlib import FULL, figure

N = 7
DEGREE = {(p, q): p + 2 * q for p in range(N) for q in range(2)}
D2 = {(p, 0): (p - 2, 1) for p in range(2, N)}
assert all(DEGREE[s] == DEGREE[t] for s, t in D2.items())
STAY = [x for x in DEGREE if x not in D2 and x not in D2.values() and x[0] < N - 2]
assert STAY == [(0, 0), (1, 0)] and [DEGREE[x] for x in STAY] == [0, 1]

ALT = ("Two rows of numbers for p from 0 to 6. The row 0 has the numbers 0 to 6 and the row 1 the numbers 2 to 8. "
       "Colored arrows go from each place p of the row 0 with p at least 2 to the place p minus 2 of the row 1, and "
       "they join equal numbers. The numbers 0 and 1 of the row 0 are in circles.")
DX, DY = 1.6, 1.7


@figure("a10-dbcx-two-rows", size=(FULL, 1.9), alt=ALT)
def two_rows(c):
    for (p, q), n in DEGREE.items():
        fade = q == 1 and (p, q) not in D2.values()
        c.label((p * DX, q * DY), str(n), pos="center", color="muted" if fade else "ink")
    for (p, q), (r, s) in D2.items():
        a, b = (p * DX, q * DY), (r * DX, s * DY)
        u, v = 0.17 * (b[0] - a[0]), 0.17 * (b[1] - a[1])
        c.arrow((a[0] + u, a[1] + v), (b[0] - u, b[1] - v), color="accent", width=1.0)
    for p, q in STAY:
        c.circle((p * DX, q * DY), 0.33, color="ink", width=0.9)
    for p in range(N):
        c.label((p * DX, -0.55), str(p), pos="below", size="scriptsize", color="muted")
    for q in range(2):
        c.label((-0.8, q * DY), f"q = {q}", pos="left", size="small", color="muted")
        c.label(((N - 0.4) * DX, q * DY), r"\cdots", pos="center")
    c.label(((N - 0.4) * DX, -0.55), "p", pos="below", size="small", color="muted")
