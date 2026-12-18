"""P3, Chapter 4, fig:slaw-maximal. A path of 40 fair signs in the band [-6, 6], with its first exit time.

The signs come from Python's random with the first seed in 1, 2, ... whose path first reaches |S_k| >= 6 at a time
tau between 18 and 30 and has no run of more than 5 equal signs. The path is drawn as a polygon through (k, S_k), the lines +-6 dashed, and tau marked with a
dot and a vertical helper line. The program checks that |S_k| < 6 for k < tau and |S_tau| = 6.
"""

import itertools
import random

from mhb.figlib import FULL, figure

N, LAM = 40, 6
for seed in range(1, 1000):
    rng = random.Random(seed)
    S, ST = [0], []
    for _ in range(N):
        ST.append(1 if rng.random() < 0.5 else -1)
        S.append(S[-1] + ST[-1])
    TAU = next((k for k in range(N + 1) if abs(S[k]) >= LAM), None)
    RUN = max(len(list(g)) for _, g in itertools.groupby(ST))
    if TAU is not None and 18 <= TAU <= 30 and RUN <= 5:
        break
assert all(abs(S[k]) < LAM for k in range(TAU)) and abs(S[TAU]) == LAM
SEED = seed
YM = max(8, max(abs(s) for s in S) + 1)

ALT = (f"A zigzag path of 40 steps of size 1 starting at 0, between dashed lines at -6 and 6. It first touches a "
       f"dashed line at step {TAU}, where a dot and a vertical line mark the time tau, and then goes on.")


@figure("p3-slaw-maximal", size=(FULL * 0.8, 2.1), aspect="auto", alt=ALT)
def maximal(c):
    c.axes(0, N + 1, -YM, YM, xlabel="k", ylabel="S_k", xticks=[10, 20, 30, 40], yticks=[-LAM, LAM],
           origin=(0, 0), over=2.0)
    c.segment((0, LAM), (N, LAM), color="muted", width=0.6, dash="dashed")
    c.segment((0, -LAM), (N, -LAM), color="muted", width=0.6, dash="dashed")
    c.path([(k, s) for k, s in enumerate(S)], color="accent", width=0.9)
    c.helper((TAU, 0), (TAU, S[TAU]))
    c.point((TAU, S[TAU]), color="ink")
    c.label((TAU, 0), r"\tau", pos="below" if S[TAU] > 0 else "above", size="footnotesize")
    c.label((N, LAM), r"\lambda", pos="right", size="footnotesize")
    c.label((N, -LAM), r"-\lambda", pos="right", size="footnotesize")
