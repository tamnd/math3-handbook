"""F1, Chapter 2, fig:quant-truth-set. The domain 1 to 24 with the truth set of "x is prime" shaded.

The program finds the primes by trial division and checks that there are nine of them.
"""

from mhb.figlib import WIDE, figure, tint


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


PRIMES = [n for n in range(1, 25) if is_prime(n)]
assert PRIMES == [2, 3, 5, 7, 11, 13, 17, 19, 23]

ALT = ("Twenty-four dots in three rows of eight, numbered 1 to 24, inside a rounded frame marked D. The dots of the "
       "primes 2, 3, 5, 7, 11, 13, 17, 19 and 23 are filled and the other dots are hollow.")

COLS, DX, DY = 8, 0.5, 0.5


@figure("f1-truth-set", size=(WIDE, 1.75), alt=ALT)
def truth_set(c):
    c.rounded_rect(-0.4, -1.35, (COLS - 1) * DX + 0.4, 0.35, 0.15, color="ink", width=0.6)
    c.label(((COLS - 1) * DX + 0.55, 0.3), "D", pos="center")
    for n in range(1, 25):
        i, j = (n - 1) % COLS, (n - 1) // COLS
        p = (i * DX, -j * DY)
        if n in PRIMES:
            c.circle(p, 0.13, color="accent", width=0.8, fill=tint("accent", 0.6))
        else:
            c.circle(p, 0.13, color="muted", width=0.6, fill="white")
        c.label(p, str(n), pos="center", size="scriptsize")
