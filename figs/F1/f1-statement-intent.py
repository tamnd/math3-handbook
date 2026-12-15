"""F1, Chapter 12, fig:statement-intent. A theorem whose statement says less than its name, beside a correct one.

(a) The statement "there is a prime p" on the numbers 0 to 20: the primes are dots, and the one witness 2 is enough
for a proof. (b) The statement "for each n there is a prime p > n": for n = 3, 8 and 14 an arc leads from n to a prime
above it, the least one, 5, 11 and 17. The method: the program finds the primes up to 20 by trial division, and the
least prime above each marked n.
"""

from mhb.figlib import FULL, figure


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, p))


N = 20
PRIMES = [p for p in range(N + 1) if is_prime(p)]
assert PRIMES == [2, 3, 5, 7, 11, 13, 17, 19]
STARTS = [3, 8, 14]
NEXT = [next(p for p in range(n + 1, 2 * n + 2) if is_prime(p)) for n in STARTS]
assert NEXT == [5, 11, 17]

ALT = ("Two panels, each with a number line from 0 to 20 and dots at the primes 2, 3, 5, 7, 11, 13, 17, 19. (a) Above "
       "the line: theorem infinitely_many_primes : there is p with p prime. The dot at 2 is in colour and marked "
       "'the proof: 2'. (b) Above the line: theorem exists_prime_gt : for each n there is p with n < p and p prime. "
       "Arcs lead from 3 to 5, from 8 to 11 and from 14 to 17.")

S = 0.25


def line(c):
    c.number_line(0, N * S, step=S, labels=False, over=0.15, arrows="->")
    for x in (0, 5, 10, 15, 20):
        c.label((x * S, 0), str(x), pos="below", size="scriptsize", gap=3)
    for p in PRIMES:
        c.point((p * S, 0), r=1.4, color="muted")


@figure("f1-statement-intent", size=(FULL, 1.6), panels=2, share=True, alt=ALT)
def intent(a, b):
    line(a)
    a.text((0, 0.95), r"\texttt{theorem infinitely\_many\_primes :}", pos="right", size="scriptsize")
    a.text((0.3, 0.68), r"\texttt{$\exists$ p : $\mathbb{N}$, p.Prime}", pos="right", size="scriptsize")
    a.point((2 * S, 0), r=2.0, color="accent", label=r"\text{the proof: } 2", pos="above", size="scriptsize")
    a.caption = "says: some prime exists"
    line(b)
    b.text((0, 0.95), r"\texttt{theorem exists\_prime\_gt :}", pos="right", size="scriptsize")
    b.text((0.3, 0.68), r"\texttt{$\forall$ n, $\exists$ p, n < p $\land$ p.Prime}", pos="right", size="scriptsize")
    for n, p in zip(STARTS, NEXT):
        b.point((n * S, 0), r=1.4, color="ink")
        h = 0.12 + 0.04 * (p - n)
        pts = [(n * S + t * (p - n) * S, 0.05 + 4 * h * t * (1 - t)) for t in [k / 24 for k in range(25)]]
        b.curve(pts, color="accent", width=0.7)
        b.point((p * S, 0), r=2.0, color="accent")
    b.caption = r"says: a prime above each $n$"
