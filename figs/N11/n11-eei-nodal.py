"""N11, Chapter 8, fig:eei-nodal. Nodal lines of u_t = sin x sin 3y + t sin 3x sin y on the square of side pi.

Inside the square u_t = 0 means 1 + 2 cos 2y + t (1 + 2 cos 2x) = 0. The program counts the domains on a grid.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
TS = ((-1, "-1", 4), (-0.5, r"-\frac12", 3), (0, "0", 3), (0.25, r"\frac14", 3), (0.5, r"\frac12", 2), (1, "1", 2))


def lines(t):
    """The lower half of the nodal set as a list of points, and True if it closes at y = pi/2."""
    a = math.acos((1 / t - 1) / 2) / 2 if t > 1 / 3 else 0.0
    xs = [PI / 2 - (PI / 2 - a) * math.cos(PI * i / 120) for i in range(121)]
    return [(x, math.acos(max(-1.0, min(1.0, -(1 + t * (1 + 2 * math.cos(2 * x))) / 2))) / 2) for x in xs], a > 0


def count(t, n=120):
    u = [[math.sin(x) * math.sin(3 * y) + t * math.sin(3 * x) * math.sin(y)
          for y in (PI * j / n for j in range(1, n))] for x in (PI * i / n for i in range(1, n))]
    seen, out = set(), 0
    for i in range(n - 1):
        for j in range(n - 1):
            if (i, j) in seen or abs(u[i][j]) < 1e-9:
                continue
            out += 1
            todo = [(i, j)]
            seen.add((i, j))
            while todo:
                a, b = todo.pop()
                for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if (0 <= c < n - 1 and 0 <= d < n - 1 and (c, d) not in seen and abs(u[c][d]) >= 1e-9
                            and u[c][d] * u[a][b] > 0):
                        seen.add((c, d))
                        todo.append((c, d))
    return out


for T, _, N in TS:
    assert count(T) == N, (T, count(T), N)

ALT = ("Six squares with the nodal lines for t = -1, -1/2, 0, 1/4, 1/2 and 1. For -1 the two diagonals, 4 domains. For "
       "-1/2, 0 and 1/4 two separate lines from the left side to the right side, 3 domains. For 1/2 and 1 one closed "
       "curve, 2 domains.")


@figure("n11-eei-nodal", size=(FULL * 0.95, 1.3), alt=ALT)
def draw(c):
    for k, (t, name, n) in enumerate(TS):
        x0 = k * 1.2
        c.polygon([(x0, 0), (x0 + 1, 0), (x0 + 1, 1), (x0, 1)], color="ink", width=0.9)
        low, closed = lines(t)
        low = [(x0 + x / PI, y / PI) for x, y in low]
        high = [(x, 1 - y) for x, y in low]
        if closed:
            c.path(low + high[::-1][1:], color="accent", width=1.2)
        else:
            c.path(low, color="accent", width=1.2)
            c.path(high, color="accent", width=1.2)
        c.label((x0 + 0.5, 1), f"t = {name}", pos="above", size="footnotesize")
        c.label((x0 + 0.5, 0), str(n), pos="below", size="footnotesize")
