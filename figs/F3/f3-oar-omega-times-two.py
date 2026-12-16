"""F3, Chapter 5, fig:oar-omega-times-two. The products 2 times omega and omega times 2.

The first row is omega copies of a pair: pair n sits at the place of the n-th point of a copy of omega, its two points
side by side, under a bracket. The second row is two copies of omega, one after the other. The program checks that both
rows are increasing, that the first row has no point with infinitely many points before it, and that the second row has
one, the first point of the second copy.
"""

from mhb.figlib import FULL, figure

L, R, N = 10.0, 0.74, 12


def omega(a, b, n=N):
    return [a + (b - a) * (1 - R ** k) for k in range(n)]


PAIRS = [(x, x + 0.32 * R ** k) for k, x in enumerate(omega(0, L))]
TWO_OMEGA = [p for pair in PAIRS for p in pair]
OMEGA_TWO = omega(0, L / 2) + omega(L / 2, L)
for xs in (TWO_OMEGA, OMEGA_TWO):
    assert all(a < b for a, b in zip(xs, xs[1:]))
assert OMEGA_TWO[N] == L / 2     # the first point of the second copy

ALT = ("Two rows of dots. The first row, 2 times omega, is a sequence of bracketed pairs of dots that crowd toward the "
       "right end; read point by point it is one copy of omega. The second row, omega times 2, is two copies of omega "
       "side by side. The first dot of the second copy is marked; infinitely many dots lie below it.")


@figure("f3-oar-omega-times-two", size=(FULL, 1.1), alt=ALT)
def omega_times_two(c):
    c.label((-0.3, 0), r"2 \cdot \omega", pos="left")
    c.label((-0.3, -1.1), r"\omega \cdot 2", pos="left")
    c.segment((0, 0), (L, 0), color="light")
    c.segment((0, -1.1), (L, -1.1), color="light")
    for k, (a, b) in enumerate(PAIRS):
        r = 1.3 if k < 8 else 0.8
        c.point((a, 0), r=r)
        c.point((b, 0), r=r)
        if k < 6:
            c.segment((a - 0.05, 0.22), (b + 0.05, 0.22), color="muted")
            c.segment((a - 0.05, 0.22), (a - 0.05, 0.14), color="muted")
            c.segment((b + 0.05, 0.22), (b + 0.05, 0.14), color="muted")
    for j, x in enumerate(OMEGA_TWO):
        if j == N:
            c.point((x, -1.1), r=2.2, color="accent")
            c.label((x, -1.1), r"\omega", pos="below", size="small", color="accent")
        else:
            c.point((x, -1.1), r=1.3 if (x % (L / 2)) < 0.42 * L else 0.8)
