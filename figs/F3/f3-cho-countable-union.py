"""F3, Chapter 7, fig:cho-countable-union. The grid of enumerations that countable choice picks.

Each A_n is countable, so it has enumerations; countable choice picks one, f_n, for each n at once. The point f_n(k)
sits in row n and column k, and the union is listed along the diagonals, by Cantor's pairing of Chapter 6. The program
checks that the path visits each point of the 5 by 5 grid once.
"""

from mhb.figlib import FULL, figure

N = 5
path = [(n, k) for d in range(N) for k in range(d + 1) for n in [d - k]]
assert len(set(path)) == len(path) == N * (N + 1) // 2

ALT = ("A grid of points with rows A_0 to A_4 and columns 0 to 4: the point in row n and column k is f_n(k), the k-th "
       "element of A_n in the enumeration f_n that countable choice picks. A path in colour runs along the diagonals "
       "f_0(0), then f_1(0) and f_0(1), then f_2(0), f_1(1), f_0(2), and so on.")


@figure("f3-cho-countable-union", size=(FULL * 0.6, 2.6), alt=ALT)
def countable_union(c):
    for n in range(N):
        c.label((-0.3, -0.5 * n), f"A_{n}", pos="left", size="footnotesize")
        for k in range(N):
            c.point((0.6 * k, -0.5 * n), r=1.4)
    for k in range(N):
        c.label((0.6 * k, 0.15), str(k), pos="above", size="scriptsize")
    c.curve([(0.6 * k, -0.5 * n) for n, k in path], width=0.7)
    c.label((0.6 * (N - 1), -0.5 * (N - 1)), "f_4(4)", pos="below", size="scriptsize")
