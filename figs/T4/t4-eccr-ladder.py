"""T4, Chapter 7, fig:eccr-ladder.

The Montgomery ladder for n = 11 = 1011 in binary. Five columns show the registers (R0, R1) as multiples of P: the
start (0, 1), then (1, 2), (2, 3), (5, 6) and (11, 12) after the digits 1, 0, 1, 1, written above the columns. In each
column after the start, the register that was doubled is filled, and the other one received the sum.

The method: the program runs the ladder on the pair of integers (m, m + 1), checks that the difference stays 1, that
the pairs are as listed and that the last left register is 11.
"""

from mhb.figlib import FULL, figure

N = 11
DIG = bin(N)[2:]
assert DIG == "1011"
COLS = [("start", (0, 1), None)]
r0, r1 = 0, 1
for d in DIG:
    if d == "0":
        r0, r1 = 2 * r0, r0 + r1
        COLS.append((d, (r0, r1), 0))
    else:
        r0, r1 = r0 + r1, 2 * r1
        COLS.append((d, (r0, r1), 1))
    assert r1 - r0 == 1
assert [c[1] for c in COLS] == [(0, 1), (1, 2), (2, 3), (5, 6), (11, 12)] and r0 == N

ALT = ("Five columns of two stacked boxes, R0 above R1. The columns are headed start, 1, 0, 1, 1 and hold the "
       "pairs 0P and 1P, 1P and 2P, 2P and 3P, 5P and 6P, 11P and 12P. In the columns headed 1 the lower box R1 "
       "is filled as the doubled register; in the column headed 0 the upper box R0 is filled. Arrows join the "
       "columns from left to right.")


@figure("t4-eccr-ladder", size=(4.5, 1.75), aspect="equal", alt=ALT)
def ladder(c):
    c.view(-1.4, 12.4, 0.3, 4.2)
    w, h, step = 1.7, 1.0, 2.6
    c.label((-0.7, 2.6), "R_0", pos="center", size="footnotesize")
    c.label((-0.7, 1.1), "R_1", pos="center", size="footnotesize")
    for i, (head, (a, b), dbl) in enumerate(COLS):
        x0 = i * step
        cx = x0 + w / 2
        c.text((cx, 3.75), head if head == "start" else f"digit {head}", pos="center", size="footnotesize",
               color="muted")
        for k, (y0, v) in enumerate(((2.1, a), (0.6, b))):
            box = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)]
            if dbl == k:
                c.region(box, color="accent", k=0.25)
            c.polygon(box, color="muted", width=0.6)
            c.label((cx, y0 + h / 2), f"{v}P", pos="center", size="footnotesize")
        if i:
            c.arrow((x0 - step + w + 0.12, 1.85), (x0 - 0.12, 1.85), color="muted")
