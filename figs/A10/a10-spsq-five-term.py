"""A10, Chapter 8, fig:spsq-five-term. The low corner of page 2 with the one differential of the five-term sequence."""

from mhb.figlib import FULL, figure

SEQ = [(1, 0), (0, 1), (2, 0)]
moves = [(p, q, p + r, q - r + 1) for p in range(4) for q in range(4) for r in range(2, 6)]
touch = [m for m in moves if min(m) >= 0 and (m[:2] in SEQ or m[2:] in SEQ)]
assert touch == [(0, 1, 2, 0)]                                   # d_2 is the only one with both ends in the quadrant

ALT = ("The places (0, 0), (1, 0), (2, 0), (0, 1), (1, 1) and (0, 2) of page 2, with the names of the objects. Gray lines "
       "join the places of total degree 1 and those of total degree 2. The places (1, 0), (0, 1) and (2, 0) are filled, "
       "the others are hollow. A colored arrow d 2 goes from (0, 1) to (2, 0).")
S = 3.0
H = 1.35


@figure("a10-spsq-five-term", size=(FULL, 2.5), alt=ALT)
def five(c):
    for n in (1, 2):
        c.segment((-0.36, H * (n + 0.12)), (S * (n + 0.12), -0.12 * H), color="light", width=1.0)
        c.label((S * (n + 0.12) + 0.05, -0.3), f"n = {n}", pos="below", size="footnotesize", color="muted")
    a, b = (0.0, H), (2 * S, 0.0)
    f = 0.16 / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2) ** 0.5
    c.arrow((a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])), (b[0] - f * (b[0] - a[0]), b[1] - f * (b[1] - a[1])),
            color="accent", width=1.2)
    c.label((S * 1.3, H * 0.35 + 0.28), "d_2", pos="center", color="accent")
    for p in range(3):
        for q in range(3 - p):
            c.point((S * p, H * q), rf"E_2^{{{p},{q}}}", pos="above right" if (p, q) != (0, 1) else "left", r=2.6,
                    hollow=(p, q) not in SEQ, size="small")
