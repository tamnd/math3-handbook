"""N6, Chapter 7, fig:fub-strong-law. Running means of the binary digits of one uniform number.

For three numbers u drawn uniform on [0, 1) (by a generator with the seeds 1, 2 and 3, which makes 4000 random
bits each), the figure plots the running mean (d_1 + ... + d_n)/n of the digits of u against n, on a logarithmic
scale from n = 1 to 4000. The digits are independent fair coins (thm:fub-binary-digits), and the strong law says
that the running mean tends to 1/2 for almost every u. The dashed lines are 1/2 +- 1/sqrt(n), two standard
deviations.

The program checks that each final mean lies within 0.03 of 1/2 and that the three paths differ.
"""

import math
import random

from mhb.figlib import FULL, figure

N = 4000
PATHS = []
for seed in (1, 2, 3):
    rng = random.Random(seed)
    s, path = 0, []
    for n in range(1, N + 1):
        s += rng.getrandbits(1)
        path.append(s / n)
    PATHS.append(path)
assert all(abs(p[-1] - 0.5) < 0.03 for p in PATHS)
assert len({round(p[-1], 6) for p in PATHS}) == 3
LN = math.log10(N)

ALT = ("Three jagged paths of running means plotted against n on a logarithmic scale from 1 to 4000. At the left "
       "they jump between 0 and 1; to the right they settle into a band around 1/2 that narrows like two dashed "
       "curves at 1/2 plus and minus one over the square root of n.")


@figure("n6-fub-strong-law", size=(FULL, 1.9), aspect="auto", alt=ALT)
def strong_law(c):
    c.axes(0, LN, 0, 1.0, xlabel="n", ylabel="", xticks=[0, 1, 2, 3], xticklabels=["1", "10", "100", "1000"],
           yticks=[0.5, 1], yticklabels=[r"\tfrac12", "1"], over=0.12, zero="")
    c.segment((0, 0.5), (LN, 0.5), color="muted", width=0.5)
    for sign in (1, -1):
        pts = [(math.log10(n), 0.5 + sign / math.sqrt(n)) for n in range(4, N + 1)]
        c.path(pts, color="muted", width=0.5, dash="dashed")
    for i, path in enumerate(PATHS):
        step = [n for n in range(1, N + 1) if n < 200 or n % 5 == 0]
        c.path([(math.log10(n), path[n - 1]) for n in step], color=f"series{i + 1}", width=0.7)
