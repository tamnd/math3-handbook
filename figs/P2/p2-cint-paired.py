"""P2, Chapter 5, fig:cint-paired (03-cint-two-samples.md). The sleep data of Student as ten segments.

Each patient gives a segment from (0, extra sleep with drug 1) to (1, extra sleep with drug 2). The values are those
of ex:desc-sleep-pairs. The program asserts that nine differences are positive and one is 0, and that the mean
difference is 1.58.
"""

from mhb.figlib import FULL, figure, style

DRUG1 = [0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0.0, 2.0]
DRUG2 = [1.9, 0.8, 1.1, 0.1, -0.1, 4.4, 5.5, 1.6, 4.6, 3.4]
D = [b - a for a, b in zip(DRUG1, DRUG2)]
assert sum(d > 1e-9 for d in D) == 9 and sum(abs(d) < 1e-9 for d in D) == 1
assert abs(sum(D) / 10 - 1.58) < 1e-9

ALT = ("Ten line segments between two vertical positions, drug 1 on the left and drug 2 on the right, with extra "
       "hours of sleep from minus 2 to 6 on the vertical axis. Nine segments rise from left to right and one is "
       "flat near 0. The starting levels spread from minus 1.6 to 3.7.")


@figure("p2-cint-paired", size=(FULL, 2.2), aspect="auto", alt=ALT)
def paired(a):
    a.axes(-0.3, 1.3, -2, 6, xlabel="", ylabel=r"\text{hours}", xticks=[0, 1], xticklabels=[r"\text{drug 1}", r"\text{drug 2}"],
           yticks=[-2, 0, 2, 4, 6], origin=(-0.3, -2), zero="", over=0.3)
    a.segment((-0.3, 0), (1.3, 0), color="light", width=style.GRID)
    for y1, y2 in zip(DRUG1, DRUG2):
        col = "accent" if y2 > y1 + 1e-9 else "muted"
        a.segment((0, y1), (1, y2), color=col, width=style.VECTOR)
        a.point((0, y1), color=col, r=1.3)
        a.point((1, y2), color=col, r=1.3)
