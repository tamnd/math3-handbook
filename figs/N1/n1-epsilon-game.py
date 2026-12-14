"""N1, Chapter 2, fig:seq-epsilon-game. One round of the epsilon game won by each player.

(a) a_n = 1/sqrt(n) and L = 0. The challenger picks epsilon = 0.2; the prover answers N = 26, since 1/sqrt(n) < 0.2
exactly when n > 25; every term from n = 26 on lies in the band. (b) a_n = (-1)^n and the claim L = 1. The
challenger picks epsilon = 1/2; whatever N the prover answers, the next odd n gives a_n = -1, outside the band. The
method: the program checks the answer N = 26 for n up to 2000 and that the odd terms of (b) miss the band.
"""

import math

from mhb.figlib import FULL, figure, style

EPS_A, N_A = 0.2, 26
assert all((1 / math.sqrt(n) < EPS_A) == (n > 25) for n in range(1, 2001))
EPS_B, L_B = 0.5, 1
assert all(abs((-1) ** n - L_B) >= EPS_B for n in range(1, 100, 2))

ALT = ("Two panels. On the left, points of a sequence fall from 1 toward 0 over n = 1 to 40; a shaded band from -0.2 "
       "to 0.2 surrounds the axis, and a dashed vertical line at n = 26 marks the answer N, after which every point "
       "is inside. On the right, points jump between 1 and -1; a shaded band from 0.5 to 1.5 surrounds the height "
       "1, and the points at -1, drawn in colour, keep falling outside it however far right you go.")


@figure("n1-epsilon-game", size=(FULL, 2.0), panels=2, aspect="auto", share=False, alt=ALT)
def epsilon_game(p, q):
    p.axes(0, 40.5, -0.35, 1.1, xlabel="n", ylabel="a_n", xticks=[10, 20, 30], yticks=[0.2, 1])
    p.region([(0, -EPS_A), (40.5, -EPS_A), (40.5, EPS_A), (0, EPS_A)], color="accent")
    p.segment((N_A, -0.35), (N_A, 1.0), color="ink", width=style.CTRL, dash="dashed")
    p.label((N_A, 1.0), "N = 26", pos="above", size="footnotesize", gap=1)
    for n in range(1, 41):
        p.point((n, 1 / math.sqrt(n)), r=1.2, color="accent" if n >= N_A else "muted")
    p.caption = r"$1/\sqrt{n}$, $\varepsilon = 0.2$: the prover wins"
    q.axes(0, 20.5, -1.3, 1.7, xlabel="n", ylabel="a_n", xticks=[5, 10, 15], yticks=[-1, 1])
    q.region([(0, L_B - EPS_B), (20.5, L_B - EPS_B), (20.5, L_B + EPS_B), (0, L_B + EPS_B)], color="accent")
    for n in range(1, 21):
        q.point((n, (-1) ** n), r=1.5, color="accent" if n % 2 else "ink")
    q.caption = r"$(-1)^n$ and $L = 1$, $\varepsilon = \tfrac12$: the challenger wins"
