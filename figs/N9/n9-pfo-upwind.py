"""N9, Chapter 2, fig:pfo-upwind. The upwind and the centered scheme on a step, with Courant number 0.8.

The data are U_j = 1 for j < 0 and 0 for j >= 0, after 10 time steps. Then the exact step has moved by 8 cells. The program
asserts that the upwind values stay in [0, 1] and decrease in j, and that the centered values have the maximum 3.16 and
the minimum -1.18.
"""

from mhb.figlib import FULL, figure

LAM, STEPS, M = 0.8, 10, 60
START = {j: 1.0 if j < 0 else 0.0 for j in range(-M, M + 1)}


def run(rule):
    u = dict(START)
    for _ in range(STEPS):
        u = {j: rule(u, j) if -M < j < M else u[j] for j in u}
    return u


UP = run(lambda u, j: (1 - LAM) * u[j] + LAM * u[j - 1])
CE = run(lambda u, j: u[j] - LAM / 2 * (u[j + 1] - u[j - 1]))
JS = range(-12, 21)
assert all(-1e-12 <= v <= 1 + 1e-12 for v in UP.values())
assert all(UP[j] >= UP[j + 1] - 1e-12 for j in range(-M, M))
assert abs(max(CE.values()) - 3.16) < 0.005 and abs(min(CE.values()) + 1.18) < 0.005
assert LAM * STEPS == 8

ALT = ("Two panels with an exact step from 1 to 0 at x = 8h, drawn as a line, and computed values as dots. (a) The dots of "
       "the upwind scheme go down from 1 to 0 smoothly over a few cells around the step. (b) The dots of the centered "
       "scheme, joined by thin lines, swing between -1.18 and 3.16 behind the step.")


@figure("n9-pfo-upwind", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def upwind(left, right):
    for c, u in ((left, UP), (right, CE)):
        c.axes(-12.5, 21.5, -1.5, 3.6, xlabel="x", ylabel="u", xticks=[8], xticklabels=["8h"],
               yticks=[0, 1, 2, 3], over=0.2, origin=(-12.5, 0), zero="")
        c.path([(-12, 1), (8, 1), (8, 0), (20, 0)], color="series1", width=1.0)
        c.path([(j, u[j]) for j in JS], color="series2", width=0.4)
        for j in JS:
            c.point((j, u[j]), color="series2", r=1.0)
