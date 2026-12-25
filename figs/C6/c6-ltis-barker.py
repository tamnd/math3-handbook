"""C6, Chapter 1, fig:ltis-barker. The Barker code of length 13, its autocorrelation, and its echo found in noise.

The record has 200 samples of the noise of examples/C6/lti with the seed 1 and standard deviation 1, and the code
begins at the time 90. The program checks the peak 13 and the bound 1 for the other values of the autocorrelation,
and the largest correlation 16.226 at 90 with the next largest 9.421, as in the test of the package."""

from mhb.figlib import FULL, figure

from _ltis import BARKER, Ax, noise

R = {k: sum(BARKER[n + k] * BARKER[n] for n in range(13) if 0 <= n + k < 13) for k in range(-16, 17)}
assert R[0] == 13 and all(abs(v) <= 1 for k, v in R.items() if k)
assert all(R[k] == (k + 1) % 2 for k in range(1, 13))
REC = noise(1, 200)
for i, s in enumerate(BARKER):
    REC[90 + i] += s
C = [sum(REC[k + i] * s for i, s in enumerate(BARKER)) for k in range(188)]
assert max(range(188), key=lambda k: C[k]) == 90 and abs(C[90] - 16.226) < 1e-3
assert abs(max(v for k, v in enumerate(C) if k != 90) - 9.421) < 1e-3

ALT = ("Four plots. The code has five times 1, twice -1, twice 1, then -1, 1, -1, 1. Its autocorrelation is a single "
       "spike of height 13 with values 0 and 1 beside it, far below a dotted triangle. The record of 200 samples looks "
       "like noise everywhere. Its correlation with the code has one spike of 16.2 at the time 90 that is much higher "
       "than all other values.")


@figure("c6-ltis-barker", size=(FULL, 3.0), panels=4, cols=2, aspect="auto", share=False, alt=ALT)
def barker(cs):
    a, b, c, d = cs
    for k in cs:
        k.view(-0.28, 2.6, -0.12, 1.27)
    w, h = 2.3, 1.05
    ax = Ax(a, (0, 13), (-1.3, 1.3), w, h, yticks=[(-1, "-1"), (1, "1")], xticks=[(12, "")], xlabel="n")
    ax.stems(list(enumerate(BARKER)), color="accent", r=1.8, width=1)
    a.label(ax(12, 0), "12", pos="below", size="scriptsize", gap=5)
    a.caption = "the code $s[n]$"
    ax = Ax(b, (-16, 16), (0, 14), w, h, xticks=[(-13, "-13"), (13, "13")], xlabel="k")
    ax.curve([(-13, 0), (0, 13), (13, 0)], color="ink", width=0.7, dash="dotted")
    ax.stems([(k, R[k]) for k in range(-15, 16)], color="accent", r=1.3)
    b.label(ax(0, 13), "13", pos="right", size="scriptsize", gap=5)
    b.caption = "autocorrelation $r_s[k]$"
    ax = Ax(c, (0, 200), (-3.8, 3.8), w, h, yticks=[(-2, "-2"), (2, "2")], xticks=[(100, ""), (200, "")], xlabel="n")
    c.label(ax(200, -3.6), "200", pos="center", size="scriptsize")
    ax.curve(list(enumerate(REC)), color="ink", width=0.5)
    c.caption = "the record"
    ax = Ax(d, (0, 200), (-11, 18), w, h, yticks=[(-10, "-10"), (10, "10")], xticks=[(100, ""), (200, "200")], xlabel="k")
    ax.curve(list(enumerate(C)), color="ink", width=0.6)
    d.point(ax(90, C[90]), color="accent", r=1.8)
    d.label(ax(90, C[90]), "k=90", pos="right", color="accent", size="scriptsize", gap=5)
    d.caption = "correlation with the code"
