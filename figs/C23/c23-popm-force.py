"""C23, Chapter 3, fig:popm-force. The elasticities of the survival s_a (bars) and of the fertilities f_a (dots)
for the life table of ex:popm-force: f = (0, 0, 0.5, 1, 1, 1, 0.8, 0.5, 0, 0, 0, 0) and s = (0.5, 0.7, 0.8, ...).

The elasticity of f_j is f_j l_j lambda^-j / T and that of s_a is the sum of those of f_j for j > a, with
T = sum j f_j l_j lambda^-j. The program checks lambda = 1.00604, the survival elasticities of the table of the
text, and that all elasticities have the sum 1.
"""

from mhb.figlib import figure

F = (0, 0, 0.5, 1, 1, 1, 0.8, 0.5, 0, 0, 0, 0)
S = (0.5, 0.7) + (0.8,) * 9
M = len(F)
ELL = [1.0]
for s in S:
    ELL.append(ELL[-1] * s)


def euler(lam):
    return sum(F[j] * ELL[j] * lam ** -(j + 1) for j in range(M))


lo, hi = 0.5, 2.0
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if euler(mid) > 1 else (lo, mid)
LAM = (lo + hi) / 2
assert abs(LAM - 1.00604) < 5e-6
T = sum((j + 1) * F[j] * ELL[j] * LAM ** -(j + 1) for j in range(M))
EF = [F[j] * ELL[j] * LAM ** -(j + 1) / T for j in range(M)]
ES = [sum(EF[a + 1:]) for a in range(M - 1)]
TABLE = (0.2024, 0.2024, 0.1677, 0.1123, 0.0683, 0.0333, 0.0111, 0, 0, 0, 0)
assert all(abs(x - y) < 5e-5 for x, y in zip(ES, TABLE)), ES
assert abs(sum(EF) + sum(ES) - 1) < 1e-12

ALT = ("Ages 1 to 12 across, elasticity up from 0 to 0.25. Bars for the elasticity of survival: 0.20 at ages 1 and "
       "2, then 0.17, 0.11, 0.07, 0.03 and 0.01 at ages 3 to 7, and none from age 8 on. Dots for the elasticity of "
       "fertility: 0 at ages 1 and 2, between 0.01 and 0.06 at ages 3 to 8, and 0 from age 9 on.")


@figure("c23-popm-force", size=(0.75 * 5.3, 2.2), aspect="auto", alt=ALT)
def force(c):
    c.axes(0, 12.6, 0, 0.25, xlabel="a", ylabel="e", xticks=[2, 4, 6, 8, 10, 12], yticks=[0.1, 0.2], over=0.02)
    for a, e in enumerate(ES, start=1):
        if e > 0:
            c.region([(a - 0.3, 0), (a + 0.3, 0), (a + 0.3, e), (a - 0.3, e)], color="series1", edge="series1")
    for a, e in enumerate(EF, start=1):
        c.point((a, e), r=1.8, color="series2")
    c.text((7.6, 0.2), "survival $s_a$", pos="right", size="footnotesize", color="series1")
    c.text((7.6, 0.165), "fertility $f_a$", pos="right", size="footnotesize", color="series2")
