"""P3, Chapter 3, fig:indep-exchange. A finite permutation of the first places of a sequence.

Above, the steps X_1, ..., X_12 of a walk (+1 a head, -1 a tail, Python's random with seed 2), with the sums S_n
under them. Below, the same steps after the permutation that reverses the places 1 to 5 and fixes every place after
5. Arrows join each place to its image. The sums S_n with n >= 5 are the same in both rows, so events such as
{S_n = 0 infinitely often} or {lim sup S_n = +∞} do not change: they are exchangeable. The program checks that the
sums agree from n = 5 on.
"""

import random

from mhb.figlib import FULL, figure

M, N = 5, 12
rng = random.Random(2)
xs = [1 if rng.random() < 0.5 else -1 for _ in range(N)]
perm = list(range(M - 1, -1, -1)) + list(range(M, N))   # place i of the new row holds xs[perm[i]]
ys = [xs[perm[i]] for i in range(N)]


def sums(v):
    s, out = 0, []
    for x in v:
        s += x
        out.append(s)
    return out


SX, SY = sums(xs), sums(ys)
assert SX[M - 1:] == SY[M - 1:]

ALT = ("Two rows of twelve boxes with the steps +1 or -1 and, under each box, the partial sum. Crossing arrows join "
       "the first five boxes of the upper row to the reversed places in the lower row; the other seven arrows are "
       "vertical. The partial sums from place 5 on agree in the two rows.")


@figure("p3-indep-exchange", size=(FULL, 1.9), aspect="auto", alt=ALT)
def exchange(c):
    for row, v, s in ((2.2, xs, SX), (0, ys, SY)):
        for i in range(N):
            hit = i < M
            c.rounded_rect(i + 0.1, row, i + 0.9, row + 0.7, 0.08, color="accent" if hit else "ink", width=0.6)
            c.text((i + 0.5, row + 0.35), "$+1$" if v[i] > 0 else "$-1$", size="footnotesize")
            c.text((i + 0.5, row - 0.25), f"${s[i]}$", size="scriptsize", color="muted" if i < M - 1 else "ink")
    for i in range(N):
        j = perm.index(i)            # place i of the upper row goes to place j of the lower row
        c.arrow((i + 0.5, 1.75), (j + 0.5, 0.75), color="accent" if i < M else "muted", width=0.5)
    c.text((-0.6, 2.55), "$X$", size="footnotesize")
    c.text((-0.6, 0.35), r"$X_\pi$", size="footnotesize")
    c.text((N + 0.2, 1.95), "$S_n$", pos="right", size="scriptsize")
    c.text((N + 0.2, -0.25), "$S_n$", pos="right", size="scriptsize")
