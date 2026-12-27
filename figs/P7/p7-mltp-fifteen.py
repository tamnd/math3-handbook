"""P7, Chapter 9, fig:mltp-fifteen. The nine smallest of the fifteen p-values of Benjamini and Hochberg (1995) and the
critical numbers of three rules at the level 0.05: 0.05/15, 0.05/(16 - k) and 0.05 k/15.
"""

from mhb.figlib import WIDE, figure

P = [0.0001, 0.0004, 0.0019, 0.0095, 0.0201, 0.0278, 0.0298, 0.0344, 0.0459, 0.3240, 0.4262, 0.5719, 0.6528, 0.7590, 1.0000]
M, Q = len(P), 0.05
LINE = [Q * k / M for k in range(1, M + 1)]
STEP = [Q / (M - k + 1) for k in range(1, M + 1)]


def last(crit):
    return max(k for k in range(1, M + 1) if P[k - 1] <= crit[k - 1])


assert last(LINE) == 4 and last(STEP) == 3 and sum(p <= Q / M for p in P) == 3 and sum(p < Q for p in P) == 9
assert P[9] > 0.05

ALT = ("Nine dots that rise from nearly 0 at the rank 1 to 0.0459 at the rank 9. A straight line rises from 0.0033 at rank 1 to 0.0333 "
       "at rank 10. A curve below it rises from 0.0033 to 0.0083. A horizontal line stays at 0.0033. The dot of rank 4 is under "
       "the straight line and above the two others.")


@figure("p7-mltp-fifteen", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def fifteen(c):
    c.axes(0, 11.3, 0, 0.05, xlabel="k", ylabel="p_{(k)}", xticks=list(range(1, 11)), yticks=[0.01, 0.02, 0.03, 0.04, 0.05], over=0.0,
           zero="")
    c.curve([(k, LINE[k - 1]) for k in range(1, 11)])
    c.curve([(k, STEP[k - 1]) for k in range(1, 11)], color="ink", width=0.9, dash="dashed")
    c.segment((1, Q / M), (10, Q / M), color="muted", width=0.9)
    for k in range(1, 10):
        c.point((k, P[k - 1]), r=1.9)
    c.label((10.1, LINE[9]), "\\frac{0.05 k}{15}", pos="right", color="accent", size="footnotesize")
    c.label((10.1, STEP[9] + 0.0035), "\\frac{0.05}{16 - k}", pos="right", size="footnotesize")
    c.label((10.1, Q / M + 0.0002), "\\frac{0.05}{15}", pos="right", color="muted", size="footnotesize")
