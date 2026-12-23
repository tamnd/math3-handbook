"""T5, Chapter 11, fig:lqfm-ternary. The classes a at 2, 3, 5, 7 and R for which x^2 + y^2 = a z^2 has a zero.

The program looks for primitive zeros modulo p^3, or modulo 2^5: such a zero lifts to a zero in Q_p.
"""

from mhb.figlib import FULL, figure, tint

CLASSES = {2: [1, 3, 5, 7, 2, 6, 10, 14], 3: [1, -1, 3, -3], 5: [1, 2, 5, 10], 7: [1, -1, 7, -7], "R": [1, -1]}


def has_zero(a, p):
    if p == "R":
        return a > 0
    m = 32 if p == 2 else p ** 3
    squares = {z * z % m for z in range(m)}
    return any((1 + s - a * t) % m == 0 or (s + t - a) % m == 0 for s in squares for t in squares)


GOOD = {p: [a for a in cl if has_zero(a, p)] for p, cl in CLASSES.items()}
assert GOOD == {2: [1, 5, 2, 10], 3: [1, -1], 5: [1, 2, 5, 10], 7: [1, -1], "R": [1]}
assert pow(-1, 1, 3) == 2 and {x * x % 5 for x in range(1, 5)} == {1, 4} and -1 % 7 not in {1, 2, 4}

ALT = ("Five rows of boxes with square classes. Q_2: 1, 3, 5, 7, 2, 6, 10, 14, and 1, 5, 2, 10 are filled. Q_3: 1, "
       "-1, 3, -3, and 1, -1 are filled. Q_5: 1, 2, 5, 10, all filled. Q_7: 1, -1, 7, -7, and 1, -1 are filled. R: "
       "1, -1, and 1 is filled.")


@figure("t5-lqfm-ternary", size=(FULL, 2.4), alt=ALT)
def plot(c):
    c.view(-1.7, 12.6, -5.6, 0.75)
    for k, (p, cl) in enumerate(CLASSES.items()):
        y = -1.2 * k
        c.label((-1.0, y), r"\mathbb{R}" if p == "R" else rf"\mathbb{{Q}}_{p}", pos="center", size="small", gap=0)
        for j, a in enumerate(cl):
            x, on = 0.7 + 1.55 * j, a in GOOD[p]
            c.rounded_rect(x - 0.68, y - 0.46, x + 0.68, y + 0.46, 0.1, color="accent" if on else "muted",
                           width=0.9 if on else 0.5, fill=tint("accent", 0.6) if on else None)
            c.label((x, y), str(a), pos="center", size="footnotesize", color="ink" if on else "muted", gap=0)
