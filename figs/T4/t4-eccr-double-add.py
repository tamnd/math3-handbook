"""T4, Chapter 7, fig:eccr-double-add.

Double-and-add for n = 89 = 1011001 in binary. The seven digits stand in a row. Under the leading digit is the start
R = P; under each later digit is a D for the doubling, an A as well when the digit is 1, and the multiple of P that R
holds after the digit. The multiples are 1, then 2 and 4 and 5, 10 and 11, 22, 44, 88 and 89: six doublings and three
additions.

The method: the program runs the algorithm on the integer multiple m held in R, checks that it ends at 89 and counts
the doublings and additions against prop:eccr-double-add-cost, with L = 7 digits and s = 4 ones.
"""

from mhb.figlib import FULL, figure

N = 89
DIG = bin(N)[2:]
assert DIG == "1011001"
STEPS, m, dbl, add = [], 1, 0, 0
for d in DIG[1:]:
    ops = [("D", 2 * m)]
    m, dbl = 2 * m, dbl + 1
    if d == "1":
        ops.append(("A", m + 1))
        m, add = m + 1, add + 1
    STEPS.append((d, ops))
assert m == N and dbl == len(DIG) - 1 == 6 and add == DIG.count("1") - 1 == 3
SEQ = [1] + [v for _, ops in STEPS for _, v in ops]
assert SEQ == [1, 2, 4, 5, 10, 11, 22, 44, 88, 89]

ALT = ("The binary digits 1 0 1 1 0 0 1 of 89 in a row of boxes. Under the first digit: start, 1P. Under the "
       "others, the steps: D to 2P; D to 4P and A to 5P; D to 10P and A to 11P; D to 22P; D to 44P; D to 88P and "
       "A to 89P. Six doublings and three additions in all.")


@figure("t4-eccr-double-add", size=(FULL, 1.75), aspect="equal", alt=ALT)
def double_add(c):
    c.view(-1.9, 13.6, -3.1, 1.35)
    w = 1.9
    for i, d in enumerate(DIG):
        x0 = i * w
        c.polygon([(x0, 0), (x0 + w - 0.2, 0), (x0 + w - 0.2, 1.0), (x0, 1.0)], color="muted", width=0.6)
        c.label((x0 + (w - 0.2) / 2, 0.5), d, pos="center")
        cx = x0 + (w - 0.2) / 2
        if i == 0:
            c.text((cx, -0.65), "start", pos="center", size="footnotesize", color="muted")
            c.label((cx, -1.35), "1P", pos="center", size="footnotesize")
            continue
        for j, (op, v) in enumerate(STEPS[i - 1][1]):
            col = "accent" if op == "A" else "ink"
            c.label((cx, -0.65 - 1.2 * j), rf"\mathrm{{{op}}}", pos="center", size="footnotesize", color=col)
            c.label((cx, -1.25 - 1.2 * j), f"{v}P", pos="center", size="footnotesize", color=col)
    c.text((-1.0, 0.5), r"$n$", pos="center")
