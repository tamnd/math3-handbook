"""D14, Chapter 8, fig:bqpc-simon. One round of Simon's algorithm.

The program runs a round for n = 3 and s = 110 and checks that the four results y with s . y = 0 have the probability 1/4.
"""

from math import isclose

from mhb.figlib import figure, tint

N, S = 3, 0b110
F = {x: min(x, x ^ S) for x in range(2 ** N)}
PROB = [0.0] * 2 ** N
for y in range(2 ** N):
    for v in set(F.values()):
        PROB[y] += (sum((-1) ** bin(x & y).count("1") for x in F if F[x] == v) / 2 ** N) ** 2
assert all(isclose(p, 0 if bin(S & y).count("1") % 2 else 0.25, abs_tol=1e-12) for y, p in enumerate(PROB))

ALT = ("Two horizontal lines that start at the left with 0 to the n. On the upper line are a box H, then a tall shaded box over both lines with the words question to f, then a second box H, and "
       "a box with the word measure. After it an arrow points to the result y. The lower line goes only through the tall box and has the label f of x after it.")


@figure("d14-bqpc-simon", size=(4.5, 1.35), alt=ALT)
def draw(c):
    top, low = 1.4, 0.0
    c.segment((0.0, top), (8.9, top), width=0.8)
    c.arrow((8.9, top), (9.7, top), width=0.8)
    c.segment((0.0, low), (9.4, low), width=0.8)
    for y in (top, low):
        c.label((-0.1, y), "0^n", pos="left", size="small")
    for x in (1.1, 5.6):
        c.rounded_rect(x - 0.4, top - 0.4, x + 0.4, top + 0.4, 0.08, fill="white", color="ink", width=0.9)
        c.label((x, top), "H", pos="center", size="small")
    c.rounded_rect(2.3, low - 0.4, 4.4, top + 0.4, 0.08, fill=tint("accent", 0.8), color="accent", width=0.9)
    c.text((3.35, 0.92), "question", size="small")
    c.label((3.35, 0.48), r"\text{to } f", pos="center", size="small")
    c.rounded_rect(6.9, top - 0.4, 8.6, top + 0.4, 0.08, fill="white", color="ink", width=0.9)
    c.text((7.75, top), "measure", size="small")
    c.label((9.7, top), "y", pos="right", size="small")
    c.label((5.0, 0.03), "f(x)", pos="above", size="footnotesize")
    c.view(-0.8, 10.3, -0.55, 1.95)
