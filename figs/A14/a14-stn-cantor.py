"""A14, Chapter 3, fig:stn-cantor. The steps 0 to 3 of the Cantor set, with the intervals inside the clopen set
(C cap [0, 1/9]) cup (C cap [2/3, 1]) in the accent colour. Checked: step n has 2^n intervals of length 3^-n, each
made from one of step n - 1 by removing the open middle third; exact fractions are used; an interval is marked
exactly when it lies inside [0, 1/9] or [2/3, 1], and the marked part of step 2 is one interval of [0, 1/9] and the
two intervals of [2/3, 1]."""

from fractions import Fraction as Fr

from mhb.figlib import figure

STEPS = [[(Fr(0), Fr(1))]]
for _ in range(3):
    STEPS.append([q for a, b in STEPS[-1] for q in ((a, a + (b - a) / 3), (b - (b - a) / 3, b))])
assert all(len(s) == 2 ** n and all(b - a == Fr(1, 3 ** n) for a, b in s) for n, s in enumerate(STEPS))
MARK = [(Fr(0), Fr(1, 9)), (Fr(2, 3), Fr(1))]


def marked(iv):
    return any(u <= iv[0] and iv[1] <= v for u, v in MARK)


assert [iv for iv in STEPS[2] if marked(iv)] == [(0, Fr(1, 9)), (Fr(2, 3), Fr(7, 9)), (Fr(8, 9), 1)]
W = 4.2

ALT = ("Four rows of intervals. The top row is [0, 1]. Each lower row keeps the outer thirds of each interval above "
       "it, so the rows have 1, 2, 4 and 8 intervals. The parts inside [0, 1/9] and inside [2/3, 1] are drawn in "
       "colour from the row where they appear; the rest is black. Ticks mark 0, 1/9, 1/3, 2/3 and 1.")


@figure("a14-stn-cantor", size=(4.6, 1.5), alt=ALT)
def cantor(c):
    for n, step in enumerate(STEPS):
        y = -0.32 * n
        for a, b in step:
            c.segment((W * a, y), (W * b, y), color="accent" if marked((a, b)) else "ink", width=1.6)
    y = -0.32 * 3 - 0.1
    for t, name in ((0, "0"), (Fr(1, 9), r"\frac{1}{9}"), (Fr(1, 3), r"\frac{1}{3}"), (Fr(2, 3), r"\frac{2}{3}"),
                    (1, "1")):
        c.label((W * t, y), name, pos="below", size="scriptsize")
