"""P4, Chapter 6, fig:ctq-erlang. The probability of waiting against the number of agents.

C(c, a) from the recursion for B_k, for a = 2, 5 and 10 and the integers c with a < c <= 20. The program finds the
smallest c with C(c, a) < 0.2 and checks the values 4, 8 and 14 against the loop below.
"""

from _ctq import erlang_c
from mhb.figlib import FULL, figure

LOADS, TOP, GOAL = (2, 5, 10), 20, 0.2
FIRST = [next(c for c in range(a + 1, 100) if erlang_c(c, a) < GOAL) for a in LOADS]
assert FIRST == [4, 8, 14] and abs(erlang_c(3, 2) - 4 / 9) < 1e-12

if __name__ == "__main__":
    print("smallest numbers of agents", FIRST, [round(erlang_c(c, a), 4) for c, a in zip(FIRST, LOADS)])

ALT = ("Three falling rows of dots joined by thin lines, for the offered loads 2, 5 and 10. Each row starts high at the "
       "first number of agents above its load and falls towards 0. A dashed line marks 0.2. Rings mark the first dot "
       "of each row below this line, at 4, 8 and 14 agents.")


@figure("p4-ctq-erlang", size=(FULL, 2.3), aspect="auto", alt=ALT)
def erlang(c):
    up = 10  # the height of the probability 1 on the canvas
    c.axes(0, TOP, 0, up, xlabel="c", ylabel="C(c, a)", xticks=[2, 4, 8, 14, 20], yticks=[2, 4, 6, 8, 10],
           yticklabels=["0.2", "0.4", "0.6", "0.8", "1"], over=0.6, origin=(0, 0))
    c.path([(0, up * GOAL), (TOP, up * GOAL)], color="muted", width=0.5, dash="dashed")
    for a, f, col in zip(LOADS, FIRST, ("series1", "series2", "series3")):
        pts = [(k, up * erlang_c(k, a)) for k in range(a + 1, TOP + 1)]
        c.path(pts, color=col, width=0.4)
        for p in pts:
            c.point(p, color=col, r=1.4)
        c.point((f, up * erlang_c(f, a)), color=col, r=3.4, hollow=True)
        c.point((f, up * erlang_c(f, a)), color=col, r=1.4)
        c.label(pts[0], f"a = {a}", pos="right", color=col, size="footnotesize", gap=5)
