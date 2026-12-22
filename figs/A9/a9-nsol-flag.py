"""A9, Chapter 3, fig:nsol-flag. The flag of cor:nsol-strict-triangular for dim V = 3.

Four nested boxes V_0 = 0, V_1, V_2, V_3 = V. Three arrows, each labeled x, go from the ring of V_i into the ring of
V_{i-1}. The program checks the picture on L = n_3 acting on k^3 with V_i the span of e_1, ..., e_i: every element
of a basis of n_3 maps V_i into V_{i-1}, with exact fractions.
"""

from fractions import Fraction

from mhb.figlib import WIDE, figure, tint

N = 3


def unit(i, j):
    return [[Fraction(int((r, c) == (i, j))) for c in range(N)] for r in range(N)]


def apply(m, v):
    return [sum(m[r][k] * v[k] for k in range(N)) for r in range(N)]


E = [[Fraction(int(r == c)) for c in range(N)] for r in range(N)]   # e_1, e_2, e_3
NILP = [unit(i, j) for i in range(N) for j in range(N) if i < j]
for x in NILP:
    for i in range(1, N + 1):
        for v in E[:i]:
            w = apply(x, v)
            assert all(w[r] == 0 for r in range(i - 1, N))   # x v lies in V_{i-1}

HW = [0.4, 1.0, 1.6, 2.2]       # half widths of the boxes V_0, ..., V_3
HH = [0.3, 0.6, 0.9, 1.2]   # half heights
NAMES = [r"V_0 = 0", r"V_1", r"V_2", r"V_3 = V"]
ALT = ("Four nested boxes with a common center, labeled from the inside out V_0 = 0, V_1, V_2 and V_3 = V. Three "
       "arrows, each labeled x, point to the left: from the ring between V_3 and V_2 into the ring between V_2 and "
       "V_1, from there into the ring between V_1 and V_0, and from there into V_0.")


@figure("a9-nsol-flag", size=(WIDE, 2.3), alt=ALT)
def flag(c):
    for i in reversed(range(4)):
        c.rounded_rect(-HW[i], -HH[i], HW[i], HH[i], 0.08, fill=tint("accent", 0.93 - 0.1 * (3 - i)),
                       color="accent", width=0.6)
        c.label((0, HH[i] - 0.14), NAMES[i], pos="center", size="footnotesize")
    mid = [0.0] + [(HW[i - 1] + HW[i]) / 2 for i in range(1, 4)]
    for i in range(3, 0, -1):
        c.arrow((mid[i] - 0.08, -0.05), (mid[i - 1] + 0.08, -0.05), color="ink", width=0.6)
        c.label((mid[i] - 0.3 * (mid[i] - mid[i - 1]), -0.05), "x", pos="below", size="footnotesize")
