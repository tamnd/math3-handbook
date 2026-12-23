"""T5, Chapter 9, fig:lwit-carry. The first carry c of [a] + [b] in Z_5 for all a, b in F_5.

The table is computed twice: with fourth roots of unity modulo 25, and with the polynomial of prop:lwit-carry.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

T = {a: pow(a, 5, 25) for a in range(5)}
C = [[(T[a] + T[b] - T[(a + b) % 5]) // 5 % 5 for b in range(5)] for a in range(5)]
assert all((T[a] + T[b] - T[(a + b) % 5]) % 5 == 0 for a in range(5) for b in range(5))
assert C == [[-sum(comb(5, i) // 5 * a ** i * b ** (5 - i) for i in range(1, 5)) % 5 for b in range(5)] for a in range(5)]
assert C == [[0, 0, 0, 0, 0], [0, 4, 3, 4, 0], [0, 3, 3, 0, 1], [0, 4, 0, 2, 2], [0, 0, 1, 2, 1]]

ALT = "A table of five rows and five columns. " + " ".join(f"Row {a}: {', '.join(map(str, C[a]))}." for a in range(5))


@figure("t5-lwit-carry", size=(0.7 * FULL, 2.5), aspect="equal", alt=ALT)
def plot(c):
    c.view(-2.4, 6.4, -5.2, 1.3)
    for a in range(5):
        c.label((-0.45, -a - 0.5), str(a), pos="center", size="footnotesize", color="muted")
        c.label((a + 0.5, 0.4), str(a), pos="center", size="footnotesize", color="muted")
        for b in range(5):
            q = C[a][b]
            box = [(b, -a - 1), (b + 1, -a - 1), (b + 1, -a), (b, -a)]
            c.polygon(box, color="muted", width=0.6, fill=tint("accent", 0.92 - 0.14 * q) if q else None)
            c.label((b + 0.5, -a - 0.5), str(q), pos="center", size="footnotesize", color="ink" if q else "muted")
    c.label((-1.05, -2.5), "a", pos="center", size="footnotesize")
    c.label((2.5, 0.95), "b", pos="center", size="footnotesize")
