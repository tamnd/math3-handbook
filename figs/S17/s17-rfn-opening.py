"""S17, Chapter 11, fig:rfn-opening (index.md).

c(t) = 30t/(t + 20) = 30 - 600/(t + 20). (a) 0 <= t <= 200. (b) Both branches, t != -20.
"""
from mhb.figlib import FULL, figure

c = lambda t: 30 * t / (t + 20)
for t in (0, 20, 40, 80, 580):
    assert abs(c(t) - (30 - 600 / (t + 20))) < 1e-9
assert c(40) == 20 and c(80) == 24


@figure("s17-rfn-opening", size=(FULL, 2.8), panels=2, share=False, aspect="auto", alt="Left: the concentration rises from 0 at time 0 and bends towards the dotted line at 30, reaching 20 at time 40 and 24 at time 80. Right: the same formula for all times except -20 has a second branch on the left, above the line 30, and both branches come close to the dotted lines c = 30 and t = -20.")
def opening(a, b):
    a.axes(0, 210, 0, 36, xlabel="t", ylabel="c", xticks=[40, 80, 120, 160, 200], yticks=[10, 20, 30], over=6)
    a.segment((0, 30), (210, 30), dash="dotted")
    a.function(c, 0, 205, n=300, color="accent")
    a.point((40, 20), "(40, 20)", pos="below right", color="accent", size="footnotesize")
    a.caption = "the tank, $t \\ge 0$"
    b.axes(-120, 100, -60, 110, xlabel="t", ylabel="c", xticks=[-100, 50], yticks=[30, 100], over=6,
           yticklabels=["", "100"], zero="")
    b.label((0, 30), "30", pos="left", size="footnotesize", gap=2.6, halo=True)
    b.label((0, 0), "0", pos="above left", size="footnotesize", gap=2.6)
    b.segment((-120, 30), (100, 30), dash="dotted")
    b.segment((-20, -60), (-20, 110), dash="dotted")
    b.function(c, -118, -20.5, n=400, ymax=110, color="accent")
    b.function(c, -19.5, 98, n=400, ymax=110, color="accent")
    b.caption = "all $t \\ne -20$"
