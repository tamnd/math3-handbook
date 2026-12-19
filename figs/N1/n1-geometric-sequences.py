"""N1, Chapter 2, fig:seq-geometric-sequences. The geometric sequences r^n for r = 0.5, -0.8 and 1.1.

(a) r = 0.5: the terms halve and tend to 0 from above. (b) r = -0.8: the terms change sign at each step and tend to
0 from both sides, more slowly. (c) r = 1.1: the terms grow without bound; 1.1^30 is about 17.4. Each panel shows
n = 0 to 30. The method: the program computes the terms, checks the Bernoulli bound |r|^n < 1/(n h) for |r| = 1/(1+h)
< 1, and checks 1.1^n >= 1 + 0.1 n.
"""

from mhb.figlib import FULL, figure, style

NMAX = 30
R = [0.5, -0.8, 1.1]
for r in R[:2]:
    h = 1 / abs(r) - 1
    assert all(abs(r) ** n < 1 / (n * h) for n in range(1, 200))
assert all(1.1 ** n >= 1 + 0.1 * n for n in range(200))
assert 17.4 < 1.1 ** 30 < 17.5

ALT = ("Three plots over n = 0 to 30. In the first, points start at 1 and halve at each step down to the axis. In "
       "the second, points start at 1 and jump above and below the axis with shrinking size. In the third, points "
       "start at 1 and climb ever faster, to about 17 at n = 30.")


@figure("n1-geometric-sequences", size=(FULL, 1.9), panels=3, aspect="auto", share=False, alt=ALT)
def geometric(a, b, c):
    a.axes(0, NMAX + 0.5, 0, 1.1, xlabel="n", ylabel="", xticks=[10, 20, 30], yticks=[0.5, 1])
    b.axes(0, NMAX + 0.5, -1.0, 1.1, xlabel="n", ylabel="", xticks=[10, 20], yticks=[-0.8, 1], origin=(0, -1.0))
    b.segment((0, 0), (NMAX + 0.5, 0), color="muted", width=style.CTRL, dash="dashed")
    c.axes(0, NMAX + 0.5, 0, 18.5, xlabel="n", ylabel="", xticks=[10, 20, 30], yticks=[1, 5, 10, 15])
    for cv, r in zip((a, b, c), R, strict=True):
        for n in range(NMAX + 1):
            cv.point((n, r ** n), r=1.2, color="accent")
        cv.caption = f"$r = {r:g}$"
    c.segment((0, 1), (NMAX + 0.5, 1), color="muted", width=style.CTRL, dash="dashed")
