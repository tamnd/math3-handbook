"""N16, Chapter 4, fig:wmx-characters. Two orbits of wave numbers under the transpose of a matrix.

Left: the orbit of (1, 0) for the cat matrix, whose points are pairs of Fibonacci numbers. Right: the orbit of (1, 0)
for the matrix with the rows (0, -1), (1, 0). The program asserts that the first five points on the left are different
and grow, and that the orbit on the right has exactly four points.
"""

from mhb.figlib import FULL, figure


def orbit(m, k, n):
    (a, b), (c, d) = m
    out = [k]
    for _ in range(n):
        x, y = out[-1]
        out.append((a * x + c * y, b * x + d * y))    # the transpose of m
    return out


CAT = orbit(((2, 1), (1, 1)), (1, 0), 3)
TURN = orbit(((0, -1), (1, 0)), (1, 0), 4)
assert CAT == [(1, 0), (2, 1), (5, 3), (13, 8)]
assert TURN == [(1, 0), (0, -1), (-1, 0), (0, 1), (1, 0)] and len(set(TURN)) == 4

ALT = ("Two parts of the integer grid. Left, arrows go from (1, 0) to (2, 1), to (5, 3) and to (13, 8), with longer "
       "and longer steps. Right, four arrows go around the origin through (1, 0), (0, -1), (-1, 0) and (0, 1).")


def shorten(p, q, a, b):
    """The segment from p to q without the length a at the start and b at the end."""
    d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    return (p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1])


@figure("n16-wmx-characters", size=(FULL * 0.95, 2.25), panels=2, share=False, ratios=(1.75, 1.0), alt=ALT)
def characters(left, right):
    left.grid(0, 14, 0, 9, 1.0)
    left.arrow((0, 0), (14.5, 0), color="ink", width=0.7)
    left.arrow((0, 0), (0, 9.5), color="ink", width=0.7)
    left.label((14.5, 0), "k_1", pos="right", size="footnotesize")
    left.label((0, 9.5), "k_2", pos="above", size="footnotesize")
    for p, q in zip(CAT, CAT[1:]):
        left.arrow(*shorten(p, q, 0.22, 0.3), color="accent", width=1.3)
    for p, pos in zip(CAT, ("below", "right", "below right", "below")):
        left.point(p, color="accent", r=2.4)
        left.label(p, f"({p[0]},{p[1]})", pos=pos, size="footnotesize", halo=p[1] > 0, gap=5)
    right.grid(-2, 2, -2, 2, 1.0)
    right.arrow((-2.2, 0), (2.25, 0), color="ink", width=0.7)
    right.arrow((0, -2.2), (0, 2.25), color="ink", width=0.7)
    right.label((2.25, 0), "k_1", pos="right", size="footnotesize")
    right.label((0, 2.25), "k_2", pos="above", size="footnotesize")
    for p, q in zip(TURN, TURN[1:]):
        right.arrow(*shorten(p, q, 0.1, 0.13), color="accent", width=1.3)
    for p, pos in zip(TURN[:4], ("above right", "below right", "above left", "above right")):
        right.point(p, color="accent", r=2.4)
        right.label(p, f"({p[0]},{p[1]})", pos=pos, size="footnotesize", halo=True, gap=4)
