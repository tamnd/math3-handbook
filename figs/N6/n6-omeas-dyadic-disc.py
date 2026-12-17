"""N6, Chapter 3, fig:omeas-dyadic-disc. The unit disc from inside and from outside by dyadic squares.

The closed disc x^2 + y^2 <= 1 lies in the square [-1, 1]^2. At the level k the square is cut into squares of side
2^(-k), for k = 1, 2, 3. The dark squares lie inside the disc (their farthest corner is at distance at most 1 from
the centre), and the light squares meet the disc without lying inside it (their nearest point is at distance at most
1). The dark squares have the total area a_k and the dark and light squares together the total area A_k, so
a_k <= pi <= A_k. The program counts them: (a_k, A_k) = (1, 4), (2, 3.75), (2.5625, 3.5) for k = 1, 2, 3. The Go
package examples/N6/outer computes the same counts, and finer ones that squeeze pi.
"""

import math

from mhb.figlib import FULL, figure


def squares(k):
    s = 2.0 ** -k
    n = int(2 / s)
    inner, edge = [], []
    for i in range(n):
        for j in range(n):
            x0, y0 = -1 + i * s, -1 + j * s
            x1, y1 = x0 + s, y0 + s
            far = max(abs(x0), abs(x1)) ** 2 + max(abs(y0), abs(y1)) ** 2
            nx = 0.0 if x0 <= 0 <= x1 else min(abs(x0), abs(x1))
            ny = 0.0 if y0 <= 0 <= y1 else min(abs(y0), abs(y1))
            if far <= 1:
                inner.append((x0, y0, x1, y1))
            elif nx * nx + ny * ny <= 1:
                edge.append((x0, y0, x1, y1))
    return inner, edge


LEVELS = [1, 2, 3]
DATA = [squares(k) for k in LEVELS]
AREAS = [(len(i) * 4.0 ** -k, (len(i) + len(e)) * 4.0 ** -k) for k, (i, e) in zip(LEVELS, DATA)]
assert AREAS == [(1.0, 4.0), (2.0, 3.75), (2.5625, 3.5)], AREAS
assert all(a <= math.pi <= b for a, b in AREAS)

ALT = ("Three panels, each with the unit circle over a grid of squares of side 1/2, 1/4 and 1/8. The squares inside "
       "the disc are dark and the squares that only meet it are light. Under the panels the dark area and the "
       "total area are 1 and 4, 2 and 3.75, and 2.56 and 3.5.")


@figure("n6-omeas-dyadic-disc", size=(FULL, 1.95), panels=3, alt=ALT)
def dyadic_disc(*ps):
    for p, k, (inner, edge), (a, A) in zip(ps, LEVELS, DATA, AREAS):
        for x0, y0, x1, y1 in edge:
            p.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.85, edge="muted", width=0.3)
        for x0, y0, x1, y1 in inner:
            p.region([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", k=0.45, edge="white", width=0.3)
        p.circle((0, 0), 1, color="ink", width=1.0)
        p.caption = rf"$k = {k}$: ${a:g} \le \pi \le {A:g}$"
