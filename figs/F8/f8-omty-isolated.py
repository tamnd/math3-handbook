"""F8 Chapter 8, fig:omty-isolated. The space S_1({0}) of (Z, S).

The type of the integer k stands at x = -5 (0.7)^k for k >= 0 and at x = 5 (0.7)^(-k-1) for k < 0, and the type
p_inf stands at x = 0, the common limit. The shaded basic open set is [x != k for all |k| <= 2]. The program checks
that the points of each side go strictly toward 0, that the shaded set contains p_inf and exactly the types of the k
with |k| >= 3 that are drawn, and that the points do not overlap.
"""

from mhb.figlib import FULL, figure, tint

KS = list(range(-9, 10))


def X(k):
    return -5 * 0.7 ** k if k >= 0 else 5 * 0.7 ** (-k - 1)


POS = {k: X(k) for k in KS}
OPEN = (POS[3] - 0.25, POS[-3] + 0.25)

assert all(POS[k] < POS[k + 1] < 0 for k in range(0, 9))
assert all(0 < POS[k] < POS[k + 1] for k in range(-9, -1))
assert sorted(k for k in KS if OPEN[0] < POS[k] < OPEN[1]) == [k for k in KS if abs(k) >= 3]
assert OPEN[0] < 0 < OPEN[1]
assert min(abs(POS[a] - POS[b]) for a in KS for b in KS if a != b) > 0.06

ALT = ("Dots on a line for the types of the integers. The types of 0, 1, 2 and up come from the left, the types of "
       "-1, -2 and down come from the right, and both rows get closer to a larger colored dot in the middle, the "
       "type p infinity. A shaded box around p infinity holds all dots except those of -2 to 2.")


@figure("f8-omty-isolated", size=(FULL * 0.85, 1.3), alt=ALT)
def isolated(c):
    c.rounded_rect(OPEN[0], -0.38, OPEN[1], 0.38, 0.2, fill=tint("accent", 0.85), color=tint("accent", 0.5),
                   width=0.6)
    c.label((0, 0.38), r"[\textstyle\bigwedge_{|k| \leq 2} x \neq k]", pos="above", size="footnotesize", gap=3)
    for k in KS:
        c.point((POS[k], 0), r=1.6)
        if abs(k) <= 2 or k == -3:
            c.label((POS[k], 0), str(k), pos="below", size="footnotesize", gap=4)
    c.point((0, 0), r=2.6, color="accent")
    c.label((0, 0), r"p_\infty", pos="below", size="footnotesize", gap=5)
