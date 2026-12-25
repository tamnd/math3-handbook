"""D5, Chapter 10, fig:macw-opening. The probability of an undetected error against the crossover probability p.

Two binary codes of length 7: the [7, 4] Hamming code, with 7 p^3 (1-p)^4 + 7 p^4 (1-p)^3 + p^7, and the code with the
words 0000000 and 1000000, with p (1-p)^6. The program builds the 16 words of the Hamming code, counts their weights, and
checks the value 15/128 at p = 1/2, that the first curve grows, and that the second one has its maximum at p = 1/7.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure

WORDS = [w for w in range(128) if all(sum(w >> (j - 1) & 1 for j in range(1, 8) if j >> b & 1) % 2 == 0 for b in range(3))]
A = [sum(bin(w).count("1") == i for w in WORDS) for i in range(8)]
assert A == [1, 0, 0, 7, 7, 0, 0, 1]


def hamming(p):
    return sum(A[i] * p**i * (1 - p) ** (7 - i) for i in range(1, 8))


def two(p):
    return p * (1 - p) ** 6


XS = [k / 400 for k in range(201)]
assert hamming(Fraction(1, 2)) == Fraction(15, 128)
assert all(hamming(a) < hamming(b) for a, b in zip(XS, XS[1:]))
assert max((Fraction(k, 700) for k in range(351)), key=two) == Fraction(1, 7)

ALT = ("Two curves over the crossover probability from 0 to 0.5. The curve of the Hamming code stays near 0 at first and "
       "grows to 0.117 at 0.5. The curve of the code with two words rises at once to its maximum 0.057 at 1/7, and "
       "falls to 0.008 at 0.5. The curves cross near 0.25.")


@figure("d5-macw-opening", size=(FULL * 0.8, 2.6), aspect="auto", alt=ALT)
def opening(c):
    c.axes(0, 0.5, 0, 0.125, xlabel="p", ylabel=r"P_{\mathrm{ud}}", xticks=[0, 0.1, 1 / 7, 0.2, 0.3, 0.4, 0.5],
           xticklabels=["0", "0.1", "", "0.2", "0.3", "0.4", "0.5"], yticks=[0, 0.05, 0.1],
           yticklabels=["0", "0.05", "0.1"], over=0.02)
    c.segment((1 / 7, 0), (1 / 7, two(1 / 7)), color="muted", width=0.6, dash="dashed")
    c.curve([(x, hamming(x)) for x in XS], color="series1", width=1.4)
    c.curve([(x, two(x)) for x in XS], color="series2", width=1.4, dash="dashed")
    c.point((1 / 7, two(1 / 7)), color="series2")
    c.point((0.5, 15 / 128), color="series1")
    c.label((0.5, 15 / 128), "15/128", pos="above left", size="footnotesize")
    c.label((1 / 7, two(1 / 7)), "p = 1/7", pos="above", size="footnotesize")
    c.text((0.36, 0.093), "Hamming code", pos="left", size="footnotesize", color="series1")
    c.text((0.36, 0.030), "two codewords", pos="right", size="footnotesize", color="series2")
