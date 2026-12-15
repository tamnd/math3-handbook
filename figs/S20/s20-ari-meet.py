"""S20, Chapter 2, fig:ari-meet (03-ari-graphs.md).

Lan has 215, 230, 245, ... after 1, 2, 3, ... weeks (L_n = 200 + 15n); Minh has 125, 160, 195, ... (M_n = 90 + 35n).
The dashed lines through the dots cross at n = 5.5, where no week is. After week 5 Lan has more; after week 6
Minh has more.
"""
from mhb.figlib import FULL, figure

L = [200 + 15 * n for n in range(1, 10)]
M = [90 + 35 * n for n in range(1, 10)]
x_meet = (200 - 90) / (35 - 15)
assert x_meet == 5.5 and L[4] > M[4] and M[5] > L[5]
assert (L[4], M[4], L[5], M[5]) == (275, 265, 290, 300)
U = 100


@figure("s20-ari-meet", size=(FULL * 0.8, 2.4), aspect="auto", alt="Axes with weeks from 0 to 9 and money from 0 to 400. Lan's dots rise slowly from 215; Minh's dots rise faster from 125. Dashed lines through each set of dots cross at 5.5 weeks, between two whole weeks. At week 5 Lan has 275 and Minh 265; at week 6 Lan has 290 and Minh 300.")
def meet(c):
    c.axes(0, 9.4, 0, 4.2, xlabel=r"\text{week } n", ylabel="", xticks=list(range(1, 10)), yticks=[1, 2, 3, 4],
           yticklabels=["100", "200", "300", "400"])
    c.function(lambda x: (200 + 15 * x) / U, 0, 9.3, color="series1", dash="dashed", width=0.6)
    c.function(lambda x: (90 + 35 * x) / U, 0, 9.3, color="series2", dash="dashed", width=0.6)
    for n in range(1, 10):
        c.point((n, L[n - 1] / U), color="series1", r=2.2)
        c.point((n, M[n - 1] / U), color="series2", r=2.2)
    c.segment((x_meet, 0), (x_meet, (200 + 15 * x_meet) / U), color="muted", dash="dotted")
    c.label((x_meet, 0.05), "5.5", pos="above right", size="scriptsize", color="muted")
    c.text((9.3, L[-1] / U), "Lan", pos="below right", size="footnotesize", color="series1")
    c.text((9.3, M[-1] / U), "Minh", pos="right", size="footnotesize", color="series2")
