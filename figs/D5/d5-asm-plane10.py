"""D5, Chapter 11, fig:asm-plane10. The weights that the code of a projective plane of order 10 would have.

The code would be a [111, 56] code, spanned by the 111 lines, with weights 0 or 3 modulo 4, with A_i = A_(111 - i), with
A_11 = 111 and with A_12 = A_15 = A_16 = 0. The other numbers were computed from the MacWilliams identity with the dual
code, which consists of the words of even weight. The program checks the sum 2^56 and the identity in all degrees.
"""

from math import comb, log10

from mhb.figlib import FULL, figure

HALF_LIST = {0: 1, 11: 111, 19: 24675, 20: 386010, 23: 18864495, 24: 78227415, 27: 2698398790, 28: 8148873195,
             31: 166383964620, 32: 415533405150, 35: 5023148053500, 36: 10604483511375, 39: 78347862432300,
             40: 141031595676060, 43: 653162390747370, 44: 1009413831402540, 47: 2982186455878665, 48: 3976279652851020,
             51: 7582305834092682, 52: 8748789607170360, 55: 10841059295003634}
A = dict(HALF_LIST) | {111 - i: x for i, x in HALF_LIST.items()}
assert sum(A.values()) == 2**56 and all(i % 4 in (0, 3) for i in A)


def krawtchouk(j, i):
    return sum((-1)**m * comb(i, m) * comb(111 - i, j - m) for m in range(j + 1))


for j in range(112):
    even = A.get(j, 0) if j % 2 == 0 else 0
    assert sum(x * krawtchouk(j, i) for i, x in A.items()) == 2**56 * even

ALT = ("Vertical lines with a dot at the top over the weights i from 0 to 55, on a logarithmic scale from 1 to 10^16. The first "
       "lines are at the weights 0, 11 and 19 with the numbers 1, 111 and 24675. From 19 on the lines stand at all weights "
       "with the remainder 0 or 3 after division by 4 and grow to about 10^16 at 55. The line at 19 is dark and marked.")


@figure("d5-asm-plane10", size=(FULL, 2.4), aspect="auto", alt=ALT)
def plane(c):
    c.axes(0, 56, 0, 16, xlabel="i", ylabel="A_i", xticks=[0, 11, 19, 27, 35, 43, 51], xticklabels=["0", "11", "19", "27", "35", "43", "51"],
           yticks=[0, 4, 8, 12, 16], yticklabels=["1", "10^4", "10^8", "10^{12}", "10^{16}"], grid=False, over=0.5, zero="")
    for i, x in HALF_LIST.items():
        color = "ink" if i == 19 else "accent"
        c.segment((i, 0), (i, log10(x)), color=color, width=1.6)
        c.point((i, log10(x)), color=color, r=1.9)
    c.label((11, log10(111)), "111", pos="above", size="footnotesize", gap=4)
    c.label((19, log10(24675)), "A_{19} = 24675", pos="above left", size="footnotesize", gap=4)
