"""D15, Chapter 4, fig:fing-alice-bob. Alice and Bob test two files of n = 10^6 bits for equality with a fingerprint.

Alice sends a random point r and the value A(r) mod p, for a prime p with n^2 < p <= 2n^2. The program checks that
2 * 10^12 < 2^41, so each number fits in 41 bits, and that the exchange costs at most 2 * 41 + 1 = 83 bits. It also
checks by trial division that the least prime above 10^12 is 10^12 + 39. This prime has 40 bits, so with it the
exchange costs 2 * 40 + 1 = 81 bits.
"""

from mhb.figlib import FULL, figure, style

N = 10**6
BITS = (2 * N * N).bit_length()
assert 2 * N * N < 2**41 and BITS == 41
assert 2 * BITS + 1 == 83


def is_prime(m):
    if m < 2 or m % 2 == 0:
        return m == 2
    d = 3
    while d * d <= m:
        if m % d == 0:
            return False
        d += 2
    return True


P = N * N + 1
while not is_prime(P):
    P += 1
assert P == 10**12 + 39 and P.bit_length() == 40 and 2 * P.bit_length() + 1 == 81

ALT = ("Two rounded boxes, Alice on the left and Bob on the right. Each box says that its owner holds a file of 10 to "
       "the 6 bits. An upper arrow goes from Alice to Bob and carries the random point r and the value A of r mod p, "
       "two numbers of at most 41 bits. A lower arrow goes back from Bob to Alice and carries one bit, equal or not "
       "equal.")


@figure("d15-fing-alice-bob", size=(FULL, 1.5), aspect="equal", alt=ALT)
def draw(c):
    for x0, name, poly in ((0.0, "Alice", "A"), (6.0, "Bob", "B")):
        c.rounded_rect(x0, 0.0, x0 + 2.4, 1.6, 0.2, color="ink", width=style.VECTOR)
        c.text((x0 + 1.2, 1.15), name, size="footnotesize")
        c.label((x0 + 1.2, 0.45), r"\text{file of } 10^6 \text{ bits}", size="scriptsize", pos="center")
    c.arrow((2.6, 1.15), (5.8, 1.15), color="series1")
    c.label((4.2, 1.15), r"r,\ A(r) \bmod p \quad (\text{at most } 41 + 41 \text{ bits})", pos="above",
            size="scriptsize", gap=3)
    c.arrow((5.8, 0.45), (2.6, 0.45), color="series2")
    c.label((4.2, 0.45), r"\text{equal or not} \quad (1 \text{ bit})", pos="below", size="scriptsize", gap=3)
