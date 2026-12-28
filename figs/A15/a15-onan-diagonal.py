"""A15, Chapter 10, fig:onan-diagonal. The three families of lines on the points [x, y, 1].

The program uses the cyclic group of order 7, written additively. It checks that the third factor moves [x, y, 1] along the
points with the same difference x - y, and that two of the three lines through a point meet only there."""

from mhb.figlib import figure

N, P = 7, (2, 4)


def orbit(p, factor):
    x, y = p
    if factor == 1:
        return {((x + s) % N, y) for s in range(N)}
    if factor == 2:
        return {(x, (y + s) % N) for s in range(N)}
    return {((x - s) % N, (y - s) % N) for s in range(N)}  # [x, y, s] = [x - s, y - s, 0]


ORB = [orbit(P, f) for f in (1, 2, 3)]
assert all(len(o) == N for o in ORB)
assert ORB[2] == {(x, y) for x in range(N) for y in range(N) if (x - y - P[0] + P[1]) % N == 0}
assert ORB[0] & ORB[1] == ORB[0] & ORB[2] == ORB[1] & ORB[2] == {P}

ALT = ("A square grid of 7 times 7 dots. Thin lines go through the dots in three directions: horizontal, vertical and rising to "
       "the right. One dot is larger. The horizontal line, the vertical line and the slanted line through it are thick. The "
       "slanted line leaves the square at the top and goes on in the lower right corner.")


@figure("a15-onan-diagonal", size=(2.94, 2.75), alt=ALT)
def diagonal(c):
    def slanted(d):
        """The points with x - y = d mod N, as one or two pieces."""
        return [[p for p in ((x, x - e) for x in range(N)) if 0 <= p[1] < N] for e in (d % N, d % N - N)]

    for k in range(N):
        c.segment((0, k), (N - 1, k), color="muted", width=0.4)
        c.segment((k, 0), (k, N - 1), color="muted", width=0.4)
        for piece in slanted(k):
            if len(piece) > 1:
                c.segment(piece[0], piece[-1], color="muted", width=0.4)
    c.segment((0, P[1]), (N - 1, P[1]), color="accent", width=1.5)
    c.segment((P[0], 0), (P[0], N - 1), color="accent", width=1.5)
    for piece in slanted(P[0] - P[1]):
        assert set(piece) <= ORB[2]
        c.segment(piece[0], piece[-1], color="accent", width=1.5)
    for x in range(N):
        for y in range(N):
            c.point((x, y), r=1.2)
    c.point(P, r=3.0, color="accent")
    c.label((3, -0.25), "x", pos="below")
    c.label((-0.25, 3), "y", pos="left")
