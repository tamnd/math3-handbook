"""C7, Chapter 3, fig:spst-astar. The points that two searches finish on a grid with a wall.

The grid has 26 times 13 points with steps of length 1, and the wall takes 13 of them. The program runs alg:spst-astar
from s = (6, 6) to t = (20, 6) with the guess 0 and with the sum of the two distances along the axes. Ties go to the
larger distance and then to the smaller number. It checks that both paths have the length 22 and that 284 and 74 points
are finished."""

from mhb.figlib import FULL, figure

W, H = 26, 13
WALL = {(x, y) for x in range(W) for y in range(H) if x == 14 and 3 <= y <= 9 or y in (3, 9) and 11 <= x <= 14}
S, T = (6, 6), (20, 6)


def search(guess):
    dist, last, done = {S: 0}, {}, []
    while T not in done:
        u = min((v for v in dist if v not in done), key=lambda v: (dist[v] + guess(v), -dist[v], v[0] + W * v[1]))
        done.append(u)
        for dx, dy in ((1, 0), (0, 1), (-1, 0), (0, -1)):
            w = u[0] + dx, u[1] + dy
            if 0 <= w[0] < W and 0 <= w[1] < H and w not in WALL and w not in done and dist[u] + 1 < dist.get(w, 999):
                dist[w], last[w] = dist[u] + 1, u
    path = [T]
    while path[-1] != S:
        path.append(last[path[-1]])
    assert dist[T] == len(path) - 1 == 22
    return done, path


ZERO = search(lambda v: 0)
SUM = search(lambda v: abs(v[0] - T[0]) + abs(v[1] - T[1]))
assert len(WALL) == 13 and W * H - len(WALL) == 325 and (len(ZERO[0]), len(SUM[0])) == (284, 74)
assert set(SUM[0]) <= set(ZERO[0])

ALT = ("Two copies of a grid of 26 times 13 points with a wall in the shape of a bracket that is open to the left. The "
       "start s is left of the wall and the target t is right of it. (a) Large dots fill a wide region around s that "
       "reaches from the left side past the wall to t; 41 points at the right side are small. (b) Large dots fill a "
       "small region between s and the wall and a thin strip below the wall to t. In both panels a line of 22 steps goes "
       "from s around the wall to t.")


def draw(c, run):
    done, path = run
    c.view(-0.8, W - 0.2, -0.8, H - 0.2)
    for x, y in sorted(WALL):
        c.polygon([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], fill="ink",
                  color="ink", width=0.3)
    c.scatter([(x, y) for x in range(W) for y in range(H) if (x, y) not in WALL and (x, y) not in done], color="muted",
              r=0.45)
    c.scatter(done, color="accent", r=1.5)
    c.polyline(path, color="ink", width=1.0)
    c.point(S, "s", pos="above left", r=2.4, halo=True, size="small")
    c.point(T, "t", pos="right", r=2.4, halo=True, size="small")


@figure("c7-spst-astar", size=(FULL, 1.75), panels=2, alt=ALT)
def astar(a, b):
    draw(a, ZERO)
    a.caption = "guess 0: 284 points"
    draw(b, SUM)
    b.caption = "guess with both axes: 74 points"
