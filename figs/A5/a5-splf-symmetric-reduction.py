"""A5, Chapter 2, fig:splf-symmetric-reduction. The leading-term algorithm on x^3 + y^3 + z^3.

Three steps, by the leading exponent (3,0,0), (2,1,0), (1,1,1): subtract e_1^3, then -3 e_1 e_2, then 3 e_3, and the
remainder is 0. The program does the algorithm on polynomials stored as dicts of exponents and checks each remainder.
"""

from collections import Counter

from mhb.figlib import figure


def mul(f, g):
    h = Counter()
    for a, ca in f.items():
        for b, cb in g.items():
            h[tuple(x + y for x, y in zip(a, b))] += ca * cb
    return {k: v for k, v in h.items() if v}


def add(f, g, s=1):
    h = Counter(f)
    for k, v in g.items():
        h[k] += s * v
    return {k: v for k, v in h.items() if v}


E1 = {(1, 0, 0): 1, (0, 1, 0): 1, (0, 0, 1): 1}
E2 = {(1, 1, 0): 1, (1, 0, 1): 1, (0, 1, 1): 1}
E3 = {(1, 1, 1): 1}
F = {(3, 0, 0): 1, (0, 3, 0): 1, (0, 0, 3): 1}
STEPS = [mul(E1, mul(E1, E1)), {k: -3 * v for k, v in mul(E1, E2).items()}, {k: 3 * v for k, v in E3.items()}]
r = F
leads = []
for s in STEPS:
    leads.append(max(r))
    r = add(r, s, -1)
assert leads == [(3, 0, 0), (2, 1, 0), (1, 1, 1)] and r == {}
assert max(add(F, STEPS[0], -1)) == (2, 1, 0) and add(add(F, STEPS[0], -1), STEPS[1], -1) == {(1, 1, 1): 3}

ALT = ("Four boxes in a row joined by arrows. First box: x cubed plus y cubed plus z cubed, leading exponent 3, 0, 0. "
       "Arrow: subtract e 1 cubed. Second box: minus 3 times the sum of x squared y over six terms, minus 6 x y z, "
       "leading exponent 2, 1, 0. Arrow: subtract minus 3 e 1 e 2. Third box: 3 x y z, leading exponent 1, 1, 1. "
       "Arrow: subtract 3 e 3. Last box: 0.")

X = [0.0, 3.05, 5.75, 7.55]
HALF = [0.85, 1.25, 0.55, 0.3]
BODY = [r"x^3 + y^3 + z^3", r"-3\sum x^2y - 6xyz", r"3xyz", r"0"]
LEAD = [r"(3,0,0)", r"(2,1,0)", r"(1,1,1)", None]
SUB = [r"-\,e_1^3", r"-\,(-3e_1e_2)", r"-\,3e_3"]
H = 0.27


@figure("a5-splf-symmetric-reduction", size=(5.3, 1.3), alt=ALT)
def steps(c):
    for i in range(3):
        a, b = X[i] + HALF[i] + 0.08, X[i + 1] - HALF[i + 1] - 0.08
        c.arrow((a, 0), (b, 0), color="ink", width=0.6)
        c.label(((a + b) / 2, 0), SUB[i], pos="above", size="footnotesize", color="accent", gap=4)
    for x, w, body, lead in zip(X, HALF, BODY, LEAD):
        c.rounded_rect(x - w, -H, x + w, H, 0.1, color="ink", width=0.6, fill="white")
        c.label((x, 0), body, pos="center", size="footnotesize")
        if lead:
            c.label((x, -H), r"\text{lead } " + lead, pos="below", size="scriptsize", color="muted", gap=3)
