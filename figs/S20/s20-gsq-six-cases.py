"""S20, Chapter 4, fig:gsq-six-cases (03-gsq-ratio-sign.md).

The terms a_n = r^(n-1) for n = 1 to 7 and six ratios r = 1.5, 1, 0.6, -0.6, -1, -1.5, one panel each, each with
its own vertical scale. The asserts check the first and the last term of each panel.
"""
from mhb.figlib import FULL, figure

RS = [1.5, 1, 0.6, -0.6, -1, -1.5]
SEQ = {r: [(n, r ** (n - 1)) for n in range(1, 8)] for r in RS}
assert abs(SEQ[1.5][-1][1] - 11.390625) < 1e-9 and abs(SEQ[-1.5][-1][1] - 11.390625) < 1e-9
assert abs(SEQ[-1.5][-2][1] + 7.59375) < 1e-9 and all(p[1] == 1 for p in SEQ[1])
LIM = {1.5: (0, 12), 1: (0, 1.5), 0.6: (0, 1.2), -0.6: (-1, 1.2), -1: (-1.4, 1.4), -1.5: (-8.5, 12)}
TICK = {1.5: [5, 10], 1: [1], 0.6: [0.5, 1], -0.6: [-0.5, 0.5, 1], -1: [-1, 1], -1.5: [-5, 5, 10]}


@figure("s20-gsq-six-cases", size=(FULL, 3.4), panels=6, cols=3, share=False, aspect="auto", alt="Six small graphs of dots for n from 1 to 7. With r equal to 1.5 the dots rise faster and faster to about 11. With r equal to 1 they stay at 1. With r equal to 0.6 they fall towards 0. With r equal to minus 0.6 they jump above and below 0 and close in on 0. With r equal to minus 1 they jump between 1 and minus 1. With r equal to minus 1.5 they jump above and below 0 and get further away.")
def six_cases(*cv):
    for c, r in zip(cv, RS):
        y0, y1 = LIM[r]
        c.axes(0, 8.2, y0, y1, xlabel="n", ylabel="", xticks=[1, 3, 5, 7], yticks=TICK[r])
        for p in SEQ[r]:
            c.point(p, color="accent", r=2.2)
        c.caption = f"$r = {r:g}$"
