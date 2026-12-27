"""P6, Chapter 8, fig:mrep-filtration. The Brownian filtration and a larger one with a coin, ex:mrep-larger.

(a) Two time lines over [0, 2]. On the first, the Brownian filtration F_t grows with the path of B alone. On the
second, G_t = F_t for t < 1 and G_t = sigma(F_t, xi) for t >= 1: a fair coin xi = 1 or -1, independent of B, is shown
at the time 1. (b) The two possible paths of the G-martingale N_t = xi 1{t >= 1}, which jumps at t = 1 and so is not
a constant plus an integral against B, whose integrals are continuous.
"""

from mhb.figlib import FULL, figure

XI = (1, -1)
# The mean of N_t given G_s for s < 1 is the mean of the coin, 0 = N_s: N is a martingale with a jump.
assert sum(0.5 * xi for xi in XI) == 0

ALT = ("Two panels. The first one shows two horizontal time lines from 0 to 2, each under a band. The upper band, "
       "labelled F t, is light blue and reads path of B before and after the time 1. The lower band, labelled G t, "
       "is the same up to the time 1, where an arrow from a dot labelled xi = plus or minus 1 points down to it; after "
       "1 it is orange and reads B and xi. The second one shows the two "
       "possible paths of N: both are 0 up to the time 1, where one jumps to 1 and the other to -1, with an open "
       "dot at the end of the flat part and a filled dot at the start of the new level.")


@figure("p6-mrep-filtration", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def filtration(a, b):
    for y, name in [(2.0, "\\mathcal{F}_t"), (0.6, "\\mathcal{G}_t")]:
        a.region([(0, y - 0.25), (2, y - 0.25), (2, y + 0.25), (0, y + 0.25)], color="series1", k=0.85)
        a.arrow((0, y - 0.45), (2.25, y - 0.45), color="ink", width=0.5)
        a.label((-0.05, y), name, pos="left")
        for t in (0, 1, 2):
            a.tick((t, y - 0.45))
            a.label((t, y - 0.45), str(t), pos="below", size="scriptsize")
    a.region([(1, 0.35), (2, 0.35), (2, 0.85), (1, 0.85)], color="series2", k=0.6)
    a.text((0.5, 2.0), "path of $B$", size="footnotesize")
    a.text((0.5, 0.6), "path of $B$", size="footnotesize")
    a.text((1.5, 2.0), "path of $B$", size="footnotesize")
    a.text((1.5, 0.6), "$B$ and $\\xi$", size="footnotesize")
    a.point((1, 1.05), label="\\xi = \\pm 1", pos="right", color="series2")
    a.arrow((1, 1.0), (1, 0.9), color="series2", width=0.5)
    b.axes(0, 2, -1.3, 1.3, xlabel="t", ylabel="N_t", xticks=[1, 2], yticks=[-1, 1], over=0.25, origin=(0, 0),
           zero="")
    for xi, color in zip(XI, ["series1", "series2"]):
        b.path([(0, 0), (1, 0)], color="ink", width=0.8)
        b.path([(1, xi), (2, xi)], color=color, width=0.8)
        b.point((1, xi), color=color, r=1.6)
        b.label((2, xi), f"\\xi = {xi}", pos="above left" if xi > 0 else "below left", color=color, size="footnotesize")
    b.point((1, 0), hollow=True, r=1.6)
