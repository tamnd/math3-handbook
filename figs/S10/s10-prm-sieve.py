"""S10, Chapter 7, fig:prm-sieve. The sieve of Eratosthenes on the numbers from 1 to 100. The primes are in shaded
circles. The other numbers, the composite numbers and 1, are in grey."""

from mhb.figlib import figure, tint

K = 0.34
N = 100


def is_prime(m):
    return m > 1 and all(m % d for d in range(2, int(m ** 0.5) + 1))


def sieve(n):
    keep = [True] * (n + 1)
    keep[0] = keep[1] = False
    p = 2
    while p * p <= n:
        if keep[p]:
            for q in range(p * p, n + 1, p):
                keep[q] = False
        p += 1
    return [m for m in range(n + 1) if keep[m]]


@figure("s10-prm-sieve", size=(3.5, 3.5), alt="The numbers from 1 to 100 in ten rows of ten. The 25 primes, 2, 3, 5, 7, 11, 13 and so on up to 97, are in shaded circles. All the other numbers are in grey.")
def grid(c):
    primes = sieve(N)
    assert primes == [m for m in range(1, N + 1) if is_prime(m)] and len(primes) == 25
    for m in range(1, N + 1):
        i, j = divmod(m - 1, 10)
        p = (j * K, -i * K)
        if m in primes:
            c.circle(p, 0.155, fill=tint("accent", 0.75), color="accent", width=0.6)
            c.label(p, str(m), pos="center", size="scriptsize")
        else:
            c.label(p, r"\color{gray}" + str(m), pos="center", size="scriptsize")
