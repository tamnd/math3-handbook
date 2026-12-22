"""C9, Chapter 1, fig:secd-tv. Two laws and the set where a best distinguisher says 1.

The laws of the number of ones among 10 bits: P for bits with P(1) = 0.6, and U for fair bits. The best set is
{P > U}, which the program finds as {6, ..., 10}. It asserts that P(set) - U(set) = 0.256150 is half the sum of the
differences, and that no set of the form {j >= t} does better.
"""

from math import comb

from mhb.figlib import figure, style, tint

P = [comb(10, j) * 0.6 ** j * 0.4 ** (10 - j) for j in range(11)]
U = [comb(10, j) / 1024 for j in range(11)]
BEST = [j for j in range(11) if P[j] > U[j]]
assert BEST == [6, 7, 8, 9, 10]
D = sum(P[j] - U[j] for j in BEST)
assert abs(D - 0.256150) < 5e-7 and abs(sum(abs(p - u) for p, u in zip(P, U)) / 2 - D) < 1e-12
assert max(sum(P[t:]) - sum(U[t:]) for t in range(11)) <= D + 1e-12

ALT = ("Pairs of bars over the number of ones from 0 to 10. The dark bars of the biased bits lie further right than "
       "the light bars of the fair bits. From 6 to 10, on a shaded strip, the biased bars are the higher ones, and "
       "there the distinguisher says 1.")


@figure("c9-secd-tv", size=(4.6, 2.3), aspect="auto", alt=ALT)
def tv(c):
    c.axes(-0.5, 11.2, 0, 0.29, xlabel="", ylabel="", xticks=(), yticks=(0.1, 0.2), origin=(-0.5, 0), zero="", over=0.0)
    c.region([(5.6, 0), (10.65, 0), (10.65, 0.285), (5.6, 0.285)], color="accent", k=0.88)
    for j in range(11):
        c.label((j + 0.12, 0), str(j), pos="below", size="footnotesize")
        c.polygon([(j - 0.22, 0), (j + 0.1, 0), (j + 0.1, U[j]), (j - 0.22, U[j])], fill="white", color="ink",
                  width=style.CTRL)
        c.polygon([(j + 0.14, 0), (j + 0.46, 0), (j + 0.46, P[j]), (j + 0.14, P[j])], fill="accent",
                  color="accent", width=style.CTRL)
    c.text((8.9, 0.262), "output 1", pos="center", size="footnotesize")
    c.label((4.0, U[4]), "U", pos="above left", size="footnotesize")
    c.label((7.35, P[7]), "P", pos="above right", size="footnotesize")
