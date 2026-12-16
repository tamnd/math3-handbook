"""P2, Chapter 1, fig:desc-trimmed (02-desc-summaries.md). Three summaries as the largest sleep difference moves.

The largest of the ten sleep differences of student1908, 4.6, is replaced by v for v from 4.6 to 20. The mean is
(11.2 + v) / 10, a line from 1.58 to 3.12. The trimmed mean at alpha = 0.1 removes the least and the greatest value
and stays at 11.2 / 8 = 1.4. The median stays at 1.3. The program checks the three values at both ends.
"""

from statistics import mean, median

from mhb.figlib import FULL, figure, style

BASE = [1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 1.4]


def summaries(v):
    s = sorted(BASE + [v])
    return mean(s), mean(s[1:-1]), median(s)


for v, want in ((4.6, (1.58, 1.4, 1.3)), (20.0, (3.12, 1.4, 1.3))):
    assert all(abs(g - w) < 1e-9 for g, w in zip(summaries(v), want, strict=True)), (v, summaries(v))

ALT = ("A rising straight line for the mean, from 1.58 at v = 4.6 to 3.12 at v = 20, and two flat lines below it, "
       "the trimmed mean at 1.4 and the median at 1.3.")


@figure("p2-desc-trimmed", size=(FULL, 1.9), aspect="auto", alt=ALT)
def trimmed(a):
    a.axes(4.6, 20, 1.0, 3.4, xlabel=r"x_{(10)}", ylabel="", xticks=[4.6, 8, 12, 16, 20],
           xticklabels=["4.6", "8", "12", "16", "20"], yticks=[1.0, 1.5, 2.0, 2.5, 3.0], origin=(4.6, 1.0),
           zero="", over=0.4)
    a.function(lambda v: summaries(v)[0], 4.6, 20, color="accent", width=style.CURVE)
    a.function(lambda v: summaries(v)[1], 4.6, 20, color="ink", width=style.VECTOR)
    a.function(lambda v: summaries(v)[2], 4.6, 20, color="muted", width=style.VECTOR, dash="dashed")
    a.text((20, 3.12), "mean", pos="above left", size="footnotesize", color="accent")
    a.text((20, 1.4), "trimmed mean", pos="above left", size="footnotesize")
    a.text((20, 1.3), "median", pos="below left", size="footnotesize", color="muted")
