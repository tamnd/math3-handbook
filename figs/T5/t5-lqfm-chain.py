"""T5, Chapter 11, fig:lqfm-chain. A chain of equivalent diagonal forms over Q, from three squares to <5, 1, 5>.

The program checks each step with exact numbers: the first new entry is a sum a s^2 + b t^2 of the marked entries, and
the product of the two entries changes by a square.
"""

from math import isqrt

from mhb.figlib import FULL, figure, tint

FORMS = [(1, 1, 1), (2, 2, 1), (2, 3, 6), (5, 30, 6), (5, 1, 5)]
# the marked places of each step, and the numbers s, t with new entry = a s^2 + b t^2, up to a square
STEPS = [((0, 1), "1 + 1 = 2"), ((1, 2), "2 + 1 = 3"), ((0, 1), "2 + 3 = 5"), ((1, 2), "30 + 6 = 36")]


def square(n):
    return n >= 0 and isqrt(n) ** 2 == n


for (i, j), old, new, text in ((s[0], a, b, s[1]) for s, a, b in zip(STEPS, FORMS, FORMS[1:])):
    k = 3 - i - j
    assert old[k] == new[k] and square(old[i] * old[j] * new[i] * new[j])
    assert square((old[i] + old[j]) * new[i]) and text == f"{old[i]} + {old[j]} = {old[i] + old[j]}"

ALT = ("Five columns with three numbers each: 1, 1, 1; then 2, 2, 1; then 2, 3, 6; then 5, 30, 6; then 5, 1, 5. Arrows "
       "go from each column to the next one. The two changed numbers have boxes. Below the arrows are the sums "
       "1 + 1 = 2, 2 + 1 = 3, 2 + 3 = 5 and 30 + 6 = 36.")


@figure("t5-lqfm-chain", size=(FULL, 1.7), alt=ALT)
def plot(c):
    c.view(-0.8, 14.8, -2.6, 2.2)
    step, h = 3.5, 1.35
    for n, form in enumerate(FORMS):
        for i, a in enumerate(form):
            y = h * (1 - i)
            new = n > 0 and i in STEPS[n - 1][0]
            if new:
                c.rounded_rect(step * n - 0.55, y - 0.48, step * n + 0.55, y + 0.48, 0.1, color="accent", width=0.8,
                               fill=tint("accent", 0.7))
            c.label((step * n, y), str(a), pos="center", size="small", gap=0)
    for n, (at, text) in enumerate(STEPS):
        x0, x1 = step * n + 0.75, step * (n + 1) - 0.75
        ys = [h * (1 - i) for i in at]
        for y in ys:
            c.arrow((x0, y), (x1, y), color="ink", width=0.9)
        rest = h * (1 - (3 - sum(at)))
        c.segment((x0, rest), (x1, rest), color="muted", width=0.5, dash="dashed")
        c.label(((x0 + x1) / 2, -2.2), text, pos="center", size="footnotesize", gap=0)
