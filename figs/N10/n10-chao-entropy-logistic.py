"""N10, Chapter 10, fig:chao-entropy-logistic. The topological entropy h(mu) of the logistic map
f(x) = mu x (1 - x) for 3.4 <= mu <= 4.

The program computes h at 301 parameters from the kneading determinant of Milnor and Thurston (chaokit, 400 terms):
h = -log t*, where t* is the least zero in (0, 1) of D(t) = sum theta_i t^i, theta_i = e_1 ... e_i, with e_i = +1
or -1 as f^i(1/2) lies left or right of 1/2. The entropy is 0 up to the end mu_inf of the cascade, rises after
it, is flat at log of the golden ratio across the window of period three that opens at 1 + sqrt 8, and reaches
log 2 at mu = 4. The program checks that h is 0 for mu <= 3.565, that it never decreases along the grid, that it
agrees to 10^-3 with log(l_60 / l_59) from the lap numbers of alg:chao-laps at mu = 3.7, 3.83, 3.9 and 4, and that
h(1 + sqrt 8) is log((1 + sqrt 5)/2) to 10^-9.
"""

import math

from chaokit import kneading_entropy, laps
from logikit import MU_INF

from mhb.figlib import WIDE, figure

M0, M1, NX = 3.4, 4.0, 300
MUS = [M0 + (M1 - M0) * k / NX for k in range(NX + 1)]
H = [kneading_entropy(m) for m in MUS]
GOLD = math.log((1 + math.sqrt(5)) / 2)
P3 = 1 + math.sqrt(8)
assert all(h == 0 for m, h in zip(MUS, H) if m <= 3.565)
assert all(b >= a - 1e-9 for a, b in zip(H, H[1:]))
for mu in (3.7, 3.83, 3.9, 4.0):
    ls = laps(mu, 60)
    assert abs(kneading_entropy(mu) - math.log(ls[59] / ls[58])) < 1e-3, mu
assert abs(kneading_entropy(P3) - GOLD) < 1e-9
assert abs(H[-1] - math.log(2)) < 1e-12
SX, SY = 6.0, 3.0      # the canvas stretches mu by SX and h by SY

ALT = ("A rising staircase-like curve: h against mu from 3.4 to 4. It is 0 up to mu infinity, near 3.57, then climbs "
       "with many small flat steps, stays flat at the height log of the golden ratio over a short stretch from 1 "
       "plus the square root of 8, and ends at log 2 at mu = 4.")


@figure("n10-chao-entropy-logistic", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def entropy(c):
    c.view(SX * M0 - 0.55, SX * M1 + 0.3, -0.35, SY * 0.78)
    c.helper((SX * M0, SY * GOLD), (SX * P3, SY * GOLD))
    c.helper((SX * M0, SY * math.log(2)), (SX * M1, SY * math.log(2)))
    c.curve([(SX * m, SY * h) for m, h in zip(MUS, H)], color="accent")
    ticks = [(M0, "3.4"), (MU_INF, r"\mu_\infty"), (P3, r"1+\sqrt{8}"), (M1, "4")]
    c.axes(SX * M0, SX * M1, 0, SY * 0.7, xlabel=r"\mu", ylabel="h", xticks=[SX * t for t, _ in ticks],
           xticklabels=[s for _, s in ticks], yticks=[SY * GOLD, SY * math.log(2)],
           yticklabels=[r"\log\varphi", r"\log 2"], origin=(SX * M0, 0), zero="0", over=0.15)
