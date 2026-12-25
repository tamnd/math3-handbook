"""C6, Chapter 3, fig:fftp-costs. Complex products for each length from 2 to 200.

The program computes the mixed-radix count from the recursion and checks it against N(sum p + r - 1)."""

import math

from mhb.figlib import FULL, figure


def primes(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out


def mixed(n):
    ps = primes(n)
    return n * (sum(ps) + len(ps) - 1)


def recursion(n):
    p = primes(n)[0]
    return n * n if p == n else p * recursion(n // p) + n + n * p


def bluestein(n):
    t = (2 * n - 2).bit_length()
    L = 1 << t
    assert L >= 2 * n - 1 > L // 2
    return L * t + L + 2 * n


NS = range(2, 201)
assert all(mixed(n) == recursion(n) for n in NS)
assert all(mixed(n) == n * n if len(primes(n)) == 1 else mixed(n) < n * n or n in (4, 6, 8) for n in NS)
assert [mixed(n) for n in (4, 6, 8)] == [20, 36, 64]
assert bluestein(199) == 5518 and mixed(199) == 39601
ALT = ("Counts of products on a logarithmic axis against the length, 2 to 200. A dashed curve for the square of the "
       "length rises to 40000. Dots lie on it at the prime lengths and below it at the others from 9 on, down to "
       "about 4000 near the length 200. A solid line goes up in steps and stays between 4000 and 6000 from the "
       "length 130 on.")


@figure("c6-fftp-costs", size=(FULL, 2.8), aspect="auto", alt=ALT)
def costs(c):
    c.axes(0, 200, 0, 5, xlabel="N", ylabel="", origin=(0, 0), xticks=range(0, 201, 50), yticks=range(0, 6),
           yticklabels=["1", "10"] + ["10^{%d}" % j for j in range(2, 6)], over=0.0, zero="0")
    c.polyline([(n, 2 * math.log10(n)) for n in NS], color="ink", width=0.7, dash="dashed")
    c.polyline([(n, math.log10(bluestein(n))) for n in NS], color="ink", width=0.9)
    for n in NS:
        c.point((n, math.log10(mixed(n))), color="accent", r=1.1)
    c.label((60, 2 * math.log10(60) + 0.15), "N^2", pos="above", size="footnotesize")
    c.text((9, 3.15), "Bluestein", pos="above right", size="footnotesize", gap=0)
