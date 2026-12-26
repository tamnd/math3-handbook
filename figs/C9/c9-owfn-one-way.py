"""C9, Chapter 2, fig:owfn-one-way. The cost of the two directions of x -> x^2 mod N against the bits of N.

Forward: one product and one reduction of n-bit numbers by the school method, counted as 2 n^2 bit operations.
Backward: the heuristic cost exp((64/9)^(1/3) (ln N)^(1/3) (ln ln N)^(2/3)) of factoring N with the number field sieve,
with the term o(1) dropped. The program asserts the base 2 logarithms 21, 23 and 24.2 forward and 86.8, 116.9 and
138.7 backward for 1024, 2048 and 3072 bits.
"""

from math import log, log2

from mhb.figlib import figure, style


def forward(n):
    return log2(2 * n * n)


def backward(n):
    x = n * log(2)
    return (64 / 9 * x) ** (1 / 3) * log(x) ** (2 / 3) / log(2)


for n, f, b in ((1024, 21.0, 86.8), (2048, 23.0, 116.9), (3072, 24.2, 138.7)):
    assert abs(forward(n) - f) < 0.05 and abs(backward(n) - b) < 0.05

ALT = ("Two curves over the number of bits of N from 128 to 4096, with the base 2 logarithm of the cost on the vertical "
       "axis. The solid curve for squaring stays between 15 and 25. The dashed curve for square roots, by the number "
       "field sieve, rises from about 34 to 156 and passes 86.8 at 1024 bits and 116.9 at 2048 bits.")
assert round(backward(128)) == 34 and round(backward(4096)) == 156 and 15 <= forward(128) and forward(4096) <= 25


@figure("c9-owfn-one-way", size=(4.5, 2.3), aspect="auto", alt=ALT)
def cost(c):
    c.axes(0, 4300, 0, 170, xlabel="n", ylabel=r"\log_2", xticks=(1024, 2048, 3072, 4096), yticks=(50, 100, 150),
           zero="0", over=0.0)
    xs = [128 + 31 * k for k in range(129)]
    c.path([(n, forward(n)) for n in xs], color="series1", width=style.CURVE)
    c.path([(n, backward(n)) for n in xs], color="series2", width=style.CURVE, dash="dashed")
    for n in (1024, 2048):
        c.point((n, backward(n)), f"{backward(n):.1f}", pos="above left", color="series2", size="footnotesize")
        c.point((n, forward(n)), f"{forward(n):.0f}", pos="above", color="series1", size="footnotesize")
    c.text((3300, 24), "square a number", pos="above", size="footnotesize", color="series1", gap=4)
    c.text((2900, 112), "find a square root", pos="right", size="footnotesize", color="series2", gap=4)
