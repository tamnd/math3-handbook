"""F3, Chapter 5, fig:oar-one-plus-omega. The sums 1 + omega and omega + 1 as rows of ticks.

A copy of omega in [a, b) puts its n-th point at the fraction 1 - R**n, so the points crowd toward b. On the first row
the extra point stands before the copy, and the program checks that the whole row is again of the form "a first point,
and each point has a next one, with no last point": it is a copy of omega. On the second row the extra point is at b.
"""

from mhb.figlib import FULL, figure

L, R, N = 10.0, 0.72, 14


def omega(a, b, n=N):
    """The first n points of a copy of omega in [a, b)."""
    return [a + (b - a) * (1 - R ** k) for k in range(n)]


ONE_PLUS = [0.0] + omega(0.9, L)
PLUS_ONE = omega(0, L - 0.9) + [L]
for xs in (ONE_PLUS, PLUS_ONE):
    assert all(a < b for a, b in zip(xs, xs[1:]))
assert ONE_PLUS[-1] < L          # 1 + omega has no last point
assert PLUS_ONE[-1] == L         # omega + 1 has one

ALT = ("Two rows of dots. The first row, 1 plus omega, starts with a filled extra dot, followed by dots that crowd "
       "toward the right end; the row is again a copy of omega. The second row, omega plus 1, has dots crowding toward "
       "the right end and then a filled extra dot at the end, after all of them.")


@figure("f3-oar-one-plus-omega", size=(FULL, 1.0), alt=ALT)
def one_plus_omega(c):
    for i, (name, xs, extra) in enumerate([(r"1 + \omega", ONE_PLUS, 0), (r"\omega + 1", PLUS_ONE, len(PLUS_ONE) - 1)]):
        y = -1.0 * i
        c.segment((0, y), (L, y), color="light")
        c.label((-0.3, y), name, pos="left")
        for j, x in enumerate(xs):
            if j == extra:
                c.point((x, y), r=2.2, color="accent")
            else:
                c.point((x, y), r=1.3 if x < L - 0.5 else 0.8)
    c.label((0.0, 0), "0", pos="above", size="small")
    c.label((ONE_PLUS[1], 0), "1", pos="above", size="small")
    c.label((L, -1.0), r"\omega", pos="above", size="small", color="accent")
