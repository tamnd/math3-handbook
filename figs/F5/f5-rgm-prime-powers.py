"""F5, Chapter 1, fig:rgm-prime-powers. Two codes of the sequence (1, 0, 2) (thm:rgm-sequence-coding).

Top: the code of F2 by powers of primes, 2^(1+1) 3^(0+1) 5^(2+1) = 1500. Bottom: the code of this chapter, by
iterated pairing from the end, 1 + pi(2, 0) = 4, then 1 + pi(0, 4) = 15, then 1 + pi(1, 15) = 152. The program checks
the two numbers, and checks that the iterated pairing is a bijection from the sequences onto N on the numbers below
200, while only 27 of the numbers from 0 to 200 are codes by powers of primes.
"""

from f5kit import pair, seq_code, seq_decode

from mhb.figlib import FULL, figure, tint

assert 2 ** 2 * 3 ** 1 * 5 ** 3 == 1500
assert (1 + pair(2, 0), 1 + pair(0, 4), 1 + pair(1, 15)) == (4, 15, 152) and seq_code(1, 0, 2) == 152
assert all(seq_code(*seq_decode(z)) == z for z in range(200))


def is_prime_code(z):
    """z = 2^(a1+1) ... p_k^(ak+1) for some k >= 0: the primes that divide z are the first k primes."""
    p = 2
    while z > 1:
        if z % p:
            return False
        while z % p == 0:
            z //= p
        p += 1
        while any(p % q == 0 for q in range(2, p)):
            p += 1
    return z == 1


assert sum(is_prime_code(z) for z in range(201)) == 27 and not is_prime_code(0)

ALT = ("The sequence 1, 0, 2 on the left. An upper arrow leads to 2 squared times 3 times 5 cubed, equal to 1500. A "
       "lower arrow leads to a row of three formulas that builds the second code from the end: 1 plus pi of 2 and 0 "
       "is 4, 1 plus pi of 0 and 4 is 15, 1 plus pi of 1 and 15 is 152.")


@figure("f5-rgm-prime-powers", size=(FULL, 1.5), alt=ALT)
def prime_powers(c):
    c.view(-0.3, 6.2, -0.75, 0.95)
    c.rounded_rect(-0.25, -0.08, 0.75, 0.28, 0.1, color="accent", width=0.6, fill=tint("accent", 0.88))
    c.label((0.25, 0.1), "(1, 0, 2)", pos="center", size="small")
    c.arrow((0.8, 0.2), (1.3, 0.62), width=0.6)
    c.label((1.35, 0.65), r"2^{1+1} \cdot 3^{0+1} \cdot 5^{2+1} = 1500", pos="right", size="small")
    c.text((4.15, 0.65), "powers of primes (F2)", pos="right", size="footnotesize", color="muted")
    c.arrow((0.8, 0.0), (1.3, -0.42), width=0.6)
    steps = [r"1 + \pi(2, 0) = 4", r"1 + \pi(0, 4) = 15", r"1 + \pi(1, 15) = 152"]
    for i, s in enumerate(steps):
        x = 1.35 + 1.45 * i
        c.label((x, -0.45), s, pos="right", size="small")
        if i:
            c.arrow((x - 0.2, -0.45), (x - 0.05, -0.45), width=0.5, color="muted")
    c.text((1.35, -0.72), "iterated pairing, from the last entry", pos="right", size="footnotesize",
           color="muted")
