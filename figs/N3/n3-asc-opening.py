"""N3, Chapter 10, fig:asc-opening.

Two bounded sequences of functions with |f_n| <= 1. (a) The functions sin(n x) on [0, pi] for n = 1, 2, 4, 8. They
grow steeper with n, and no subsequence converges uniformly. (b) The functions sin(x + n) on [0, 2 pi] for
n = 6, 19, 25, 44, part of the sequence sin(x + n). All of them have slopes at most 1. The phases n - 2 pi k are
-0.283, 0.150, -0.133 and 0.018, so these four functions lie close to sin x, and a subsequence converges to it.

The method: the program checks the four phases and the sup distances |sin(x + n) - sin x| <= |n - 2 pi k| on the
samples.
"""

import math

from mhb.figlib import FULL, figure

N_A = (1, 2, 4, 8)
N_B = (6, 19, 25, 44)
COLS = ("series1", "series2", "series3", "series4")
PHASE = [n - 2 * math.pi * round(n / (2 * math.pi)) for n in N_B]
assert [round(p, 3) for p in PHASE] == [-0.283, 0.150, -0.133, 0.018]
XA = [math.pi * i / 600 for i in range(601)]
XB = [2 * math.pi * i / 600 for i in range(601)]
for n, p in zip(N_B, PHASE):
    assert max(abs(math.sin(x + n) - math.sin(x)) for x in XB) <= abs(p) + 1e-12
ALT = ("Two panels of wave graphs between -1 and 1. Left: four sine waves on 0 to pi with frequencies 1, 2, 4 and 8, "
       "the higher ones much steeper. Right: four sine waves on 0 to 2 pi, shifted by small amounts, lying almost "
       "on top of a dashed graph of sin x.")


def halo_axes(c, *args, **kw):
    """Draw the axes and put a halo under each tick label, because the curves cross them."""
    n0 = len(c.items)
    c.axes(*args, **kw)
    for it in c.items[n0:]:
        if it["kind"] == "label":
            it["halo"] = True


@figure("n3-asc-opening", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.view(-0.35, 3.95, -1.35, 1.45)
    halo_axes(a, 0, math.pi + 0.25, -1.1, 1.1, xlabel="x", ylabel="", xticks=[math.pi / 2, math.pi],
                 xticklabels=[r"\pi/2", r"\pi"], yticks=[-1, 1])
    for n, col in zip(N_A, COLS):
        a.curve([(x, math.sin(n * x)) for x in XA], color=col, width=0.7)
    a.label((math.pi / 2, 1.0), r"\sin x", pos="above", size="scriptsize", color=COLS[0])
    a.label((math.pi / 16, 1.0), r"\sin 8x", pos="above right", size="scriptsize", color=COLS[3])
    a.caption = r"$\sin nx$ for $n = 1, 2, 4, 8$"
    b.view(-0.35, 7.3, -1.35, 1.45)
    halo_axes(b, 0, 2 * math.pi + 0.45, -1.1, 1.1, xlabel="x", ylabel="", xticks=[math.pi, 2 * math.pi],
                 xticklabels=[r"\pi", r"2\pi"], yticks=[-1, 1])
    for n, col in zip(N_B, COLS):
        b.curve([(x, math.sin(x + n)) for x in XB], color=col, width=0.7)
    b.curve([(x, math.sin(x)) for x in XB], color="ink", width=0.6, dash="dashed")
    b.label((math.pi / 2, 1.0), r"\sin x", pos="above", size="scriptsize")
    b.caption = r"$\sin(x + n)$ for $n = 6, 19, 25, 44$"
