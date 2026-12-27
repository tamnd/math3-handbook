"""F13, Chapter 2, fig:focl-opening. The two cases of the proof that an irrational number can have a rational power with
an irrational exponent, and the pair that each case names."""

import math

from mhb.figlib import FULL, figure

R2 = math.sqrt(2)
assert abs((R2 ** R2) ** R2 - 2) < 1e-12

HEAD = [r"$c = \sqrt 2^{\sqrt 2}$ is", r"first pair $(\sqrt 2, \sqrt 2)$", r"second pair $(\sqrt 2^{\sqrt 2}, \sqrt 2)$"]
ROWS = [
    ("rational", True, r"power $\sqrt 2^{\sqrt 2}$ rational", r"first number rational"),
    ("irrational", False, r"power $\sqrt 2^{\sqrt 2}$ irrational",
     r"power $\bigl(\sqrt 2^{\sqrt 2}\bigr)^{\sqrt 2} = 2$ rational"),
]

ALT = ("A table with two rows, one for each case, and a column for each pair. Case 1, the number square root of 2 to the "
       "power square root of 2 is rational: the first pair, square root of 2 twice, is marked, since its power is "
       "rational; the second pair is not marked, since its first number is rational. Case 2, the number is irrational: "
       "the first pair is not marked, since its power is irrational; the second pair is marked, since its power is 2.")


@figure("f13-focl-opening", size=(FULL, 1.45), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (1.45 - 0.12) * 2.54
    c.view(0, W, 0, H)
    x = [0.1, 2.9, 7.7, W - 0.1]
    y = [H - 0.8, H - 2.05, 0.08]
    for i, t in enumerate(HEAD):
        c.text(((x[i] + x[i + 1]) / 2, H - 0.4), t, size="small")
    for r, (case, first, a, b) in enumerate(ROWS):
        top, bot = y[r] - 0.08, y[r + 1] + 0.08
        mid = (top + bot) / 2
        c.text(((x[0] + x[1]) / 2, mid), case, size="small")
        for k, t in enumerate((a, b)):
            hit = (k == 0) == first
            if hit:
                c.rounded_rect(x[k + 1] + 0.1, bot, x[k + 2] - 0.1, top, 0.12, color="accent", width=1.0)
            c.text(((x[k + 1] + x[k + 2]) / 2, mid), t, size="small", color="accent" if hit else "muted")
    c.segment((x[0], y[0]), (x[3], y[0]), color="muted", width=0.5)
