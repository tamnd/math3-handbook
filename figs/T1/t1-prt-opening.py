"""T1, Chapter 11, fig:prt-opening. The Miller-Rabin chain to the base 2 for n = 561 and for n = 577.

Write n - 1 = 2^s d with d odd. The chain is a^d, a^(2d), ..., a^(2^s d) modulo n, each term the square of the one
before. For the Carmichael number 561 = 3 · 11 · 17, with 560 = 2^4 · 35, the chain is 263, 166, 67, 1, 1: the term
67 squares to 1 but is not ±1, so 561 is composite, and gcd(66, 561) = 33, gcd(68, 561) = 17. For the prime 577,
with 576 = 2^6 · 9, the chain is 512, 186, 553, 576, 1, 1, 1 and meets -1 = 576 before the first 1. The program
computes both chains.
"""

from mhb.figlib import FULL, figure, tint


def chain(n, a):
    d, s = n - 1, 0
    while d % 2 == 0:
        d, s = d // 2, s + 1
    x, out = pow(a, d, n), []
    for _ in range(s + 1):
        out.append(x)
        x = x * x % n
    return d, s, out


D1, S1, C1 = chain(561, 2)
D2, S2, C2 = chain(577, 2)
assert (D1, S1, C1) == (35, 4, [263, 166, 67, 1, 1])
assert (D2, S2, C2) == (9, 6, [512, 186, 553, 576, 1, 1, 1])
assert pow(67, 2, 561) == 1 and (67 - 1) * 17 == 66 * 17

ALT = ("Two rows of boxes joined by arrows labelled square. The top row, n = 561, holds 263, 166, 67, 1, 1; the box "
       "67 is marked, since 67 squared is 1 modulo 561 but 67 is not plus or minus 1. The bottom row, n = 577, holds "
       "512, 186, 553, 576, 1, 1, 1, and the box 576, which is minus 1, is marked.")


@figure("t1-prt-opening", size=(FULL, 1.5), aspect="auto", alt=ALT)
def plot(c):
    w = 0.78

    def row(y, n, terms, mark, color, note):
        c.text((-0.1, y), f"n = {n}", pos="left", size="footnotesize")
        for k, t in enumerate(terms):
            x = k * 1.05
            hi = k == mark
            c.rounded_rect(x, y - 0.2, x + w, y + 0.2, 0.05, color=color if hi else "muted", width=0.6,
                           fill=tint(color, 0.85) if hi else None)
            c.label((x + w / 2, y), str(t), pos="center", size="footnotesize", math=False)
            e = "d" if k == 0 else f"{2 ** k}d"
            c.label((x + w / 2, y + 0.2), f"a^{{{e}}}", pos="above", size="tiny", color="muted", gap=1.5)
            if k + 1 < len(terms):
                c.arrow((x + w + 0.02, y), (x + 1.03, y), color="muted", width=0.5)
        c.text((len(terms) * 1.05 - 0.1, y), note, pos="right", size="scriptsize", color=color)

    row(0.75, 561, C1, 2, "series2", "67 is not ±1: composite")
    row(-0.25, 577, C2, 3, "series1", "meets −1: passes")
