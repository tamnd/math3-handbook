"""T5, Chapter 11, fig:lqfm-opening. The bad places of x^2 + y^2 = c z^2 for c = 5, 3, -1, -3.

The program looks for primitive zeros modulo p^3, or modulo 2^5: such a zero lifts to a zero in Q_p, and if there is
none, the place p is bad. The place R is bad exactly for c < 0.
"""

from mhb.figlib import FULL, figure, tint

CS, PRIMES = [5, 3, -1, -3], [2, 3, 5, 7]


def bad(c, p):
    m = 32 if p == 2 else p ** 3
    squares = {z * z % m for z in range(m)}
    # a primitive zero can be scaled so that one of its unit coordinates is 1: x = 1 (or y = 1, the same), or z = 1
    return not any((1 + s - c * t) % m == 0 or (s + t - c) % m == 0 for s in squares for t in squares)


BAD = {c: [p for p in PRIMES if bad(c, p)] + (["R"] if c < 0 else []) for c in CS}
assert BAD == {5: [], 3: [2, 3], -1: [2, "R"], -3: [3, "R"]}
assert all(len(b) % 2 == 0 for b in BAD.values())
NAMES = [r"\mathbb{Q}_2", r"\mathbb{Q}_3", r"\mathbb{Q}_5", r"\mathbb{Q}_7", r"\mathbb{R}"]

ALT = ("Four rows for c = 5, 3, -1, -3. On the left are the circle x^2 + y^2 = 5, the smaller circle x^2 + y^2 = 3, "
       "and two pairs of axes with no curve. On the right are boxes for the fields Q_2, Q_3, Q_5, Q_7 and R. Filled "
       "boxes: none for 5, Q_2 and Q_3 for 3, Q_2 and R for -1, Q_3 and R for -3.")


@figure("t5-lqfm-opening", size=(FULL, 2.75), alt=ALT)
def plot(c):
    c.view(-1.2, 14.6, -7.05, 1.15)
    for j, name in enumerate(NAMES):
        c.label((8.2 + 1.35 * j, 0.75), name, pos="center", size="footnotesize", color="muted", gap=0)
    for k, a in enumerate(CS):
        y = -0.5 - 1.8 * k
        c.segment((-0.85, y), (0.85, y), color="muted", width=0.5)
        c.segment((0, y - 0.8), (0, y + 0.8), color="muted", width=0.5)
        if a > 0:
            c.circle((0, y), 0.3 * a ** 0.5, color="accent", width=1.2)
        c.label((1.7, y), rf"x^2 + y^2 = {a if a != -1 else '-'}z^2", pos="right", size="small", gap=0)
        for j, v in enumerate([*PRIMES, "R"]):
            on, x = v in BAD[a], 8.2 + 1.35 * j
            c.rounded_rect(x - 0.45, y - 0.45, x + 0.45, y + 0.45, 0.08, color="accent" if on else "muted",
                           width=0.9 if on else 0.5, fill=tint("accent", 0.45) if on else None)
