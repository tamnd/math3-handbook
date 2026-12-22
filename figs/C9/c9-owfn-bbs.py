"""C9, Chapter 2, fig:owfn-bbs. The cycle of squares modulo 209 = 11 * 19 from the seed 2.

The program computes the states 4, 16, 47, ... and asserts that they return after 12 steps, that 4 has the order 45,
that 2 has the order 12 modulo 45, and that the low bits in one period are 001101000111.
"""

from math import cos, pi, sin

from mhb.figlib import figure, style, tint

N = 11 * 19
STATES = [4]
while (s := STATES[-1] ** 2 % N) != STATES[0]:
    STATES.append(s)
assert STATES == [4, 16, 47, 119, 158, 93, 80, 130, 180, 5, 25, 207]


def order(a, n):
    k, x = 1, a % n
    while x != 1:
        k, x = k + 1, x * a % n
    return k


assert order(4, N) == 45 and order(2, 45) == 12
BITS = "".join(str(s % 2) for s in STATES)
assert BITS == "001101000111"

ALT = ("Twelve circles on a ring, joined by arrows clockwise from the top: 4, 16, 47, 119, 158, 93, 80, 130, 180, 5, "
       "25, 207, and back to 4. The odd states are shaded. The low bit of each state stands outside the ring; from the "
       "top they are 0 0 1 1 0 1 0 0 0 1 1 1.")


@figure("c9-owfn-bbs", size=(3.4, 2.7), alt=ALT)
def ring(c):
    c.view(-4.7, 4.7, -3.9, 3.9)
    r, rad = 2.85, 0.46
    at = [(r * sin(pi * k / 6), r * cos(pi * k / 6)) for k in range(12)]
    for k, s in enumerate(STATES):
        x, y = at[k]
        c.circle((x, y), rad, color="ink", fill=tint("accent", 0.6) if s % 2 else "white")
        c.label((x, y), str(s), pos="center", size="footnotesize")
        c.label((1.27 * x, 1.27 * y), str(s % 2), pos="center", size="footnotesize",
                color="accent" if s % 2 else "ink")
        p, q = at[k], at[(k + 1) % 12]
        d = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        c.arrow((p[0] + u[0] * (rad + 0.05), p[1] + u[1] * (rad + 0.05)),
                (q[0] - u[0] * (rad + 0.05), q[1] - u[1] * (rad + 0.05)))
    c.label((0, 0), r"s \mapsto s^2 \bmod 209", pos="center", size="footnotesize")
