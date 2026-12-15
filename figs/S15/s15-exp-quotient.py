"""S15, Chapter 1, fig:exp-quotient.

The quotient 2^5 / 2^3 written as a fraction of boxes: 5 factors 2 above the bar and 3 below. Each factor of the
denominator is crossed out with one factor of the numerator, and the 5 - 3 = 2 factors left are shaded.
"""
from mhb.figlib import WIDE, figure, style

M, N = 5, 3
assert 2 ** M // 2 ** N == 2 ** (M - N) == 4
B, S = 0.6, 0.85


def box(c, x, y, shade=None, color="ink"):
    c.polygon([(x, y), (x + B, y), (x + B, y + B), (x, y + B)], fill=shade, color=color, width=style.VECTOR)
    c.label((x + B / 2, y + B / 2), "2", pos="center")


def cross(c, x, y):
    c.segment((x + 0.08 * B, y + 0.08 * B), (x + 0.92 * B, y + 0.92 * B), color="muted", width=style.VECTOR)


@figure("s15-exp-quotient", size=(WIDE, 1.6), alt="A fraction with five boxes 2 above the bar and three boxes 2 below it. Three boxes above and the three boxes below are crossed out; two boxes above stay. To the right: equals 2 to the 2.")
def quotient(c):
    for k in range(M):
        x = k * S
        box(c, x, 0.2, shade="accent!30" if k >= N else None, color="accent" if k >= N else "ink")
        if k < N:
            cross(c, x, 0.2)
    for k in range(N):
        x = k * S + (M - N) * S / 2 - 0.85
        x = k * S
        box(c, x, -0.2 - B)
        cross(c, x, -0.2 - B)
    c.segment((-0.15, 0), ((M - 1) * S + B + 0.15, 0), color="ink", width=style.VECTOR)
    c.label(((M - 1) * S + B + 0.5, 0), r"= 2^{5-3} = 2^2", pos="right")
