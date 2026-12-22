"""T2, Chapter 9, fig:cyfd-irregular. The odd primes below 200, with the irregular ones and their indices.

The program computes the Bernoulli numbers modulo p up to B_{p-3} from their recursion, and checks the indices of the
example of Section 8, the 37 regular primes of the 45, and the count of 64 irregular primes among the 166 from 5 to 1000.
"""

from mhb.figlib import FULL, figure, tint


def indices(p):
    inv = [0, 1] + [0] * (p - 2)
    for a in range(2, p):
        inv[a] = (p - p // a) * inv[p % a] % p
    b = [1]
    for k in range(1, p - 2):
        s, c = 0, 1
        for j in range(k):
            s = (s + c * b[j]) % p
            c = c * (k + 1 - j) % p * inv[j + 1] % p
        b.append(-s * inv[k + 1] % p)
    return [k for k in range(2, p - 2, 2) if b[k] == 0]


PRIMES = [p for p in range(3, 1000) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
IDX = {p: indices(p) for p in PRIMES}
SMALL = [p for p in PRIMES if p < 200]
IRR = {p: IDX[p] for p in SMALL if IDX[p]}
assert IRR == {37: [32], 59: [44], 67: [58], 101: [68], 103: [24], 131: [22], 149: [130], 157: [62, 110]}
assert len(SMALL) == 45 and sum(1 for p in PRIMES if p >= 5) == 166 and sum(1 for p in PRIMES if IDX[p]) == 64
COLS = 9
assert len(SMALL) % COLS == 0

ALT = ("Forty-five boxes in five rows with the odd primes from 3 to 199. Eight boxes are dark and have a second line with "
       "the indices: 37 with 32, 59 with 44, 67 with 58, 101 with 68, 103 with 24, 131 with 22, 149 with 130, and 157 with "
       "62 and 110.")


@figure("t2-cyfd-irregular", size=(FULL, 2.1), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.05, COLS + 0.05, -0.05, 5.05)
    for i, p in enumerate(SMALL):
        x, y = i % COLS, 4 - i // COLS
        box = [(x + 0.04, y + 0.06), (x + 0.96, y + 0.06), (x + 0.96, y + 0.94), (x + 0.04, y + 0.94)]
        ks = IRR.get(p)
        c.polygon(box, fill="accent" if ks else tint("accent", 0.85), color=tint("accent", 0.5), width=0.5)
        c.label((x + 0.5, y + (0.68 if ks else 0.5)), str(p), pos="center", size="footnotesize", color="white" if ks else "ink")
        if ks:
            c.label((x + 0.5, y + 0.28), "k = " + ", ".join(map(str, ks)), pos="center", size="tiny", color="white")
