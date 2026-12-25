"""G6, Chapter 5, fig:divl-wp-divisor. The divisor of wp - e on a torus: a double pole at 0 and two zeros.

The parallelogram has the periods 1 and tau = 0.35 + 1.05i and its centre at 0. (a) The zeros a and -a are different.
(b) The half period 1/2 is a double zero, and it is drawn on both sides of the parallelogram. The program computes wp
and wp' by a sum over the lattice and checks that wp(a) = wp(-a), that wp'(a) != 0 and that wp'(1/2) = 0. The lattice
sum of wp - wp(a) has the degree 1 + 1 - 2 = 0.
"""

from mhb.figlib import FULL, figure

W1, W2 = 1.0, 0.35 + 1.05j
A = 0.27 + 0.21j
LAT = [m * W1 + n * W2 for m in range(-60, 61) for n in range(-60, 61) if (m, n) != (0, 0)]


def wp(z):
    return 1 / z ** 2 + sum(1 / (z - w) ** 2 - 1 / w ** 2 for w in LAT)


def dwp(z):
    return -2 / z ** 3 - sum(2 / (z - w) ** 3 for w in LAT)


assert abs(wp(A) - wp(-A)) < 1e-9
assert abs(dwp(A)) > 1
assert abs(dwp(W1 / 2)) < 1e-2 and abs(wp(W1 / 2) - wp(-W1 / 2)) < 1e-9

ALT = ("Two panels, each a tinted parallelogram with an accent square marked minus 2 at its centre 0. (a) Two dots a "
       "and minus a, opposite to each other through the centre. (b) Two dots at the middle of the right side and the "
       "middle of the left side, marked omega 1 over 2 and minus omega 1 over 2.")


def xy(z):
    return (z.real, z.imag)


def base(c):
    corners = [xy((s * W1 + t * W2) / 2) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.region(corners, color="accent", k=0.9, edge="ink", width=0.7)
    s = 0.028
    c.polygon([(-s, -s), (s, -s), (s, s), (-s, s)], fill="accent", color="accent", width=0.5)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=4)
    c.label((0, 0), "-2", pos="above", size="footnotesize", gap=4, color="accent")


@figure("g6-divl-wp-divisor", size=(FULL * 0.9, 1.75), panels=2, share=True, alt=ALT)
def plot(a, b):
    base(a)
    a.point(xy(A), "a", pos="above", r=2.2, size="footnotesize")
    a.point(xy(-A), "-a", pos="below", r=2.2, size="footnotesize")
    base(b)
    b.point((0.5, 0), r=2.8)
    b.point((-0.5, 0), r=2.8)
    b.label((0.5, 0), r"\frac{\omega_1}{2}", pos="right", gap=5)
    b.label((-0.5, 0), r"-\frac{\omega_1}{2}", pos="left", gap=5)
