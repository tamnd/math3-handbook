"""P1, Chapter 12, fig:periodic-chain. The Ehrenfest chain with three balls has period 2.

Panel (a): the state is the number of balls in the left urn, 0 to 3; a ball chosen uniformly at random changes urn,
so the chain goes from k to k - 1 with probability k/3 and to k + 1 with probability (3 - k)/3. Each step changes
the parity of the state, so the even states (shaded) and the odd states alternate. Panel (b): the return probability
P^n(0, 0) for n = 0 to 20, as stems. It is 0 at odd n and tends to 1/4 along even n, twice the stationary value
pi(0) = 1/8. The program computes P^n exactly with fractions and checks P^2(0, 0) = 1/3, P^n(0, 0) = 0 at odd n, the
stationary law (1, 3, 3, 1)/8, and that P^20(0, 0) is within 1e-4 of 1/4.
"""

from fractions import Fraction as F

from c12kit import chain

from mhb.figlib import FULL, figure, style

M = 3
P = [[F(0)] * (M + 1) for _ in range(M + 1)]
for k in range(M + 1):
    if k > 0:
        P[k][k - 1] = F(k, M)
    if k < M:
        P[k][k + 1] = F(M - k, M)
PI = [F(1, 8), F(3, 8), F(3, 8), F(1, 8)]
assert all(sum(PI[i] * P[i][j] for i in range(M + 1)) == PI[j] for j in range(M + 1))
NMAX = 20
RET = []
row = [F(1)] + [F(0)] * M
for n in range(NMAX + 1):
    RET.append(row[0])
    row = [sum(row[i] * P[i][j] for i in range(M + 1)) for j in range(M + 1)]
assert RET[2] == F(1, 3) and all(RET[n] == 0 for n in range(1, NMAX + 1, 2))
assert abs(float(RET[20]) - 0.25) < 1e-4
ALT = ("Two panels. (a) Four circles 0, 1, 2, 3 in a row, with arrows both ways between neighbours; circles 0 and 2 "
       "are shaded. (b) Stems at n = 0 to 20: at odd n they are zero, at even n they fall from 1 toward a dashed line "
       "at 1/4.")


def frac(x):
    f = F(x).limit_denominator(12)
    return str(f.numerator) if f.denominator == 1 else rf"{f.numerator}/{f.denominator}"


@figure("p1-periodic-chain", size=(FULL, 2.0), panels=2, share=False, aspect="auto", ratios=(1.25, 1), alt=ALT)
def periodic(a, b):
    a.aspect = "equal"
    chain(a, [[float(x) for x in r] for r in P], [(1.5 * k, 0.0) for k in range(M + 1)], [str(k) for k in range(M + 1)],
          [90] * (M + 1), rad=0.3, fmt=frac, k=0.25, fills=["accent", None, "accent", None])
    a.text((2.25, -0.8), "even states shaded", pos="center", size="footnotesize", color="muted")
    a.caption = "the chain"
    b.axes(0, NMAX + 0.8, 0, 1.08, xlabel="n", ylabel="", xticks=[0, 5, 10, 15, 20], yticks=[0.25, 0.5, 1],
           origin=(0, 0), zero="", over=0.0)
    b.segment((0, 0.25), (NMAX + 0.5, 0.25), color="ink", width=style.CONSTR, dash="dashed")
    for n, r in enumerate(RET):
        if r > 0:
            b.segment((n, 0), (n, float(r)), color="accent", width=style.VECTOR)
        b.point((n, float(r)), color="accent", r=1.3)
    b.caption = r"$P^n(0, 0)$"
