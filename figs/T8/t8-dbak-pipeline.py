"""T8, Chapter 6, fig:dbak-pipeline. Linear form, first bound, reduction and table for the Fibonacci numbers with equal digits.

The program checks the first bound n < 10^15, the convergent denominator, the bound n <= 82 for all nine digits, and the table.
"""

from decimal import Decimal as D, getcontext

from mhb.figlib import figure, tint

getcontext().prec = 80
PHI = (1 + D(5).sqrt()) / 2
LP, LT = PHI.ln(), D(10).ln()
C = D("1.4") * 30**6 * 81 * D(3).sqrt() * 4 * (1 + D(2).ln()) * LP * 2 * LT * D(320).ln()
M = 10**15
assert M * LP > D("2.3").ln() + C * (1 + D(M).ln())
TAU = LP / LT


def dist(x):
    return abs(x - x.to_integral_value())


q0, q1, x = 0, 1, TAU
while q1 <= 6 * M:
    x = 1 / (x - int(x))
    q0, q1 = q1, int(x) * q1 + q0
assert q1 == 9146274886090674
LAST = 0
for c0 in range(1, 10):
    nu = (9 / (c0 * D(5).sqrt())).ln() / LT
    eps = dist(nu * q1) - M * dist(TAU * q1)
    assert eps > 0
    LAST = max(LAST, int((2 * q1 / eps).ln() / LP))
assert LAST == 82
F = [0, 1]
while len(F) <= LAST:
    F.append(F[-1] + F[-2])
assert [f for f in F if len(str(f)) > 1 and len(set(str(f))) == 1] == [55]

BOX = [("linear form", r"0 < \lvert\Gamma\rvert < 2.3\,\varphi^{-n}"), ("first bound", "n < 10^{15}"), ("reduction", r"n \leq 82"),
       ("table", "F_{10} = 55")]
ALT = ("Four boxes from left to right, joined by arrows. Linear form: 0 < |Gamma| < 2.3 phi^-n. First bound: n < 10^15. Reduction: "
       "n at most 82. Table: F_10 = 55.")


@figure("t8-dbak-pipeline", size=(5.2, 1.15), aspect="auto", alt=ALT)
def plot(c):
    c.view(-0.1, 15.3, -1, 1)
    x = 0.0
    wide = [4.6, 3.0, 2.6, 2.9]
    for k, (name, tex) in enumerate(BOX):
        w = wide[k]
        c.polygon([(x, -0.8), (x + w, -0.8), (x + w, 0.8), (x, 0.8)], fill=tint("accent", 0.8) if k == 1 else "white", color="ink",
                  width=0.7)
        c.text((x + w / 2, 0.36), name, size="footnotesize")
        c.label((x + w / 2, -0.32), tex, pos="center", size="footnotesize")
        if k < 3:
            c.arrow((x + w + 0.05, 0), (x + w + 0.63, 0), color="ink", width=0.8)
        x += w + 0.68
