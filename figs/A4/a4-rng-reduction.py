"""A4, Chapter 1, fig:rng-reduction. The reduction Z -> Z/5 as a winding of the number line onto five points.

The integers 0, 1, ..., 19 lie on a spiral that makes one turn every five steps, so the integer k sits on the ray of
its residue k mod 5. The five rays end in the five points of Z/5 on a circle outside the spiral. The integers on one
ray are the class of that residue, and the class of 0, the kernel 5Z, is drawn on the accent ray. The program checks
that k and k + 5 lie on one ray and that the reduction respects sums and products.
"""

import math

from mhb.figlib import WIDE, figure, style, tint

N, K = 5, 20
assert all((a + b) % N == ((a % N) + (b % N)) % N and a * b % N == (a % N) * (b % N) % N
           for a in range(-10, 10) for b in range(-10, 10))


def angle(k):
    return math.pi / 2 - 2 * math.pi * k / N     # clockwise from the top, like a clock


def place(k, r0=0.55, dr=0.11):
    r = r0 + dr * k
    return (r * math.cos(angle(k)), r * math.sin(angle(k)))


assert all(abs(math.atan2(*reversed(place(k))) - math.atan2(*reversed(place(k + N)))) < 1e-9 for k in range(K - N))
RO = 0.55 + 0.11 * K + 0.25    # the radius of the circle of Z/5

ALT = ("A spiral that starts near the centre and turns clockwise four times. The integers 0 to 19 are dots on it, "
       "five to a turn. Five rays leave the centre at the angles of a regular pentagon, and each ray passes through "
       "the integers of one class mod 5, such as 0, 5, 10, 15, and ends at a ringed point labelled with the class "
       "0, 1, 2, 3 or 4 on an outer circle.")


@figure("a4-rng-reduction", size=(WIDE, 3.0), alt=ALT)
def reduction(c):
    c.circle((0, 0), RO, color="muted", width=style.CONSTR)
    for j in range(N):
        a = angle(j)
        end = (RO * math.cos(a), RO * math.sin(a))
        col = "accent" if j == 0 else "muted"
        c.segment((0, 0), end, color=col, width=style.CONSTR if j else style.CTRL, dash="dashed")
        c.point(end, color=col, r=2.4)
        c.label(end, rf"\bar{{{j}}}", pos=math.degrees(a), size="footnotesize", color=col)
    steps = 400
    pts = [place((K - 0.5) * t / steps) for t in range(steps + 1)]
    c.curve(pts, color="ink", width=style.VECTOR)
    for k in range(K):
        col = "accent" if k % N == 0 else "ink"
        c.point(place(k), color=col, r=1.8)
        c.label(place(k), str(k), pos=math.degrees(angle(k)) + 90, size="tiny", color=col, halo=True)
