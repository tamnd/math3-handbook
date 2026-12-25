"""D14, Chapter 5, fig:bppr-walk. A walk with coins in a row of 30 rooms after 0, 10, 100 and 1000 steps.

The program computes the exact law with fractions of floats: from each room the walker goes left with probability 1/4,
right with probability 1/4, and stays otherwise. At an end the move out of the row is a stay.
"""

from mhb.figlib import FULL, figure, tint

N = 30
SHOW = (0, 10, 100, 1000)

law, LAWS = [1.0] + [0.0] * (N - 1), {}
for step in range(max(SHOW) + 1):
    if step in SHOW:
        LAWS[step] = law
    law = [law[i] / 2 + law[max(i - 1, 0)] / 4 + law[min(i + 1, N - 1)] / 4 for i in range(N)]
assert all(abs(sum(p) - 1) < 1e-9 for p in LAWS.values())
assert LAWS[100][29] < 1e-3 and 0.029 < min(LAWS[1000]) < max(LAWS[1000]) < 0.038

TOP = {0: 1.0, 10: 0.4, 100: 0.12, 1000: 0.05}
assert all(max(LAWS[s]) <= TOP[s] for s in SHOW)

ALT = ("Four bar charts of the probability of each of the 30 rooms. After 0 steps there is one bar of height 1 "
       "at room 1. After 10 steps the bars fall from about 0.3 to 0 within the first eight rooms. After 100 "
       "steps they fall slowly from about 0.11 to almost 0 at room 30. After 1000 steps all bars are near the "
       "dashed line at 1/30, a little above it at the left and a little below it at the right.")


@figure("d14-bppr-walk", size=(FULL, 2.7), panels=4, cols=2, aspect="auto", alt=ALT)
def walk(*panels):
    for c, s in zip(panels, SHOW):
        top = TOP[s]
        c.axes(0, N + 2, 0, 1.13, xlabel="", ylabel="", xticks=[1, 10, 20, 30], yticks=[0.5, 1],
               yticklabels=[f"{top / 2:g}", f"{top:g}"], zero="", over=0.0)
        for i, p in enumerate(LAWS[s]):
            if p > 1e-4:
                c.polygon([(i + 0.6, 0), (i + 1.4, 0), (i + 1.4, p / top), (i + 0.6, p / top)], width=0.3,
                          color="accent", fill=tint("accent", 0.5))
        c.path([(0, 1 / N / top), (N + 0.5, 1 / N / top)], dash="dashed", width=0.8)
        c.text((17, 0.86), f"{s} steps", size="footnotesize")
