"""A4, Chapter 6, fig:irrt-shift. The coefficients of Phi_5(x) and of Phi_5(x + 1).

Before the shift every coefficient is 1. After it the coefficients are the binomial coefficients C(5, k + 1), so
Phi_5(x + 1) = x^4 + 5x^3 + 10x^2 + 10x + 5, an Eisenstein polynomial at 5. The program computes the shift by Horner's
rule and checks the coefficients and the three conditions of the criterion.
"""

from math import comb

from mhb.figlib import FULL, figure, tint

PHI5 = [1, 1, 1, 1, 1]


def shift(f, a):
    out = [0]
    for c in reversed(f):
        new = [0] * (len(out) + 1)
        for i, b in enumerate(out):        # out * (x + a)
            new[i + 1] += b
            new[i] += a * b
        new[0] += c
        out = new
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


SH = shift(PHI5, 1)
assert SH == [5, 10, 10, 5, 1] == [comb(5, k + 1) for k in range(5)]
assert SH[-1] % 5 and all(c % 5 == 0 for c in SH[:-1]) and SH[0] % 25

ALT = ("Two column charts over the exponents 0 to 4. Left: five columns of height 1, the coefficients of "
       "x^4 + x^3 + x^2 + x + 1. Right: the columns 5, 10, 10, 5 and 1, the coefficients of Phi_5(x + 1), with a "
       "dashed line at every multiple of 5; all columns but the last end on such a line.")


def chart(c, coeffs, name, lines):
    c.axes(-0.6, 4.6, 0, 11, xlabel="", ylabel="", xticks=range(5), yticks=[0, 5, 10], origin=(-0.6, 0), zero="",
           over=0.3)
    for y in lines:
        c.segment((-0.6, y), (4.6, y), color="muted", width=0.4, dash="dashed")
    for k, v in enumerate(coeffs):
        div = k < 4 and v % 5 == 0
        c.polygon([(k - 0.3, 0), (k + 0.3, 0), (k + 0.3, v), (k - 0.3, v)], color="accent", width=0.6,
                  fill=tint("accent", 0.55 if div else 0.85))
        c.label((k, v), str(v), pos="above", size="scriptsize")
    c.label((2, 12.6), name, pos="center", size="footnotesize")


@figure("a4-irrt-shift", size=(FULL, 1.9), panels=2, aspect="auto", alt=ALT)
def shift_fig(a, b):
    chart(a, PHI5, r"\Phi_5(x)", [])
    chart(b, SH, r"\Phi_5(x + 1)", [5, 10])
