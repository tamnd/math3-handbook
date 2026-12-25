"""D5, Chapter 5, fig:ffc-chien. The logarithms of the values of f = x^3 + x^2 + alpha^12 x + alpha^5 at alpha^k.

The program runs the Chien search in F_16, alpha^4 = alpha + 1, compares each value with a direct evaluation, and checks
that the roots are alpha^2, alpha^7 and alpha^11.
"""

from mhb.figlib import FULL, figure

EXP = [1]
for _ in range(14):
    a = EXP[-1] << 1
    EXP.append(a ^ 0b10011 if a & 16 else a)
LOG = {a: k for k, a in enumerate(EXP)}
assert len(LOG) == 15 and EXP[4] == 0b0011  # alpha generates, and alpha^4 = alpha + 1


def mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[(LOG[a] + LOG[b]) % 15]


F = [EXP[5], EXP[12], 1, 1]
W, VALUES = F[:], []
for k in range(15):
    VALUES.append(W[0] ^ W[1] ^ W[2] ^ W[3])
    direct = 0
    for a in reversed(F):
        direct = mul(direct, EXP[k]) ^ a
    assert direct == VALUES[-1]
    W = [mul(w, EXP[i]) for i, w in enumerate(W)]
ROOTS = [k for k, v in enumerate(VALUES) if v == 0]
assert ROOTS == [2, 7, 11]
assert [LOG.get(v) for v in VALUES] == [14, 10, None, 0, 11, 2, 14, None, 3, 13, 9, None, 9, 8, 9]
ZERO = -2

ALT = ("A plot with k from 0 to 14 on the horizontal axis and the logarithm of the value on the vertical axis from 0 to 14. "
       "Below 0 there is one more line for the value 0. The logarithms are 14, 10, 0, 11, 2, 14, 3, 13, 9, 9, 8, 9 at the k "
       "that are not roots, with no pattern. Three larger points at k = 2, 7 and 11 lie on the line for the value 0.")


@figure("d5-ffc-chien", size=(FULL, 2.5), aspect="auto", alt=ALT)
def chien(c):
    c.axes(0, 14.6, ZERO, 14.8, xlabel="k", ylabel="", origin=(-0.6, ZERO), xticks=list(range(15)),
           yticks=[ZERO, 0, 5, 10, 14], yticklabels=["0", "1", r"$\alpha^5$", r"$\alpha^{10}$", r"$\alpha^{14}$"],
           over=0.3, zero="0")
    for k, v in enumerate(VALUES):
        y = LOG.get(v, ZERO)
        c.segment((k, ZERO), (k, y), color="muted", width=0.6)
        c.point((k, y), color="accent" if v == 0 else "ink", r=3.4 if v == 0 else 2.2)
    for k in ROOTS:
        c.label((k, ZERO), rf"\alpha^{{{k}}}", pos="above", size="footnotesize", color="accent", gap=6)
