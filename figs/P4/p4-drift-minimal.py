"""P4, Chapter 3, fig:drift-minimal. Solutions of the hitting system on {0, 1, 2, ...} for the walk with p = 0.6.

The system h(0) = 1, h(x) = 0.6 h(x + 1) + 0.4 h(x - 1) for x >= 1 has the solutions h_B(x) = 1 - B + B (2/3)^x.
The program checks the system for the curves that it draws, B = 1 (the minimal nonnegative solution, the probability
to hit 0), B = 1/2, B = 0 and B = 1.3, which becomes negative.
"""

from mhb.figlib import FULL, figure

R, TOP = 2 / 3, 14


def sol(b):
    return [1 - b + b * R ** x for x in range(TOP + 2)]


CURVES = {1.0: "series1", 0.5: "series2", 0.0: "series3", 1.3: "muted"}
for b in CURVES:
    h = sol(b)
    assert h[0] == 1 and all(abs(0.6 * h[x + 1] + 0.4 * h[x - 1] - h[x]) < 1e-12 for x in range(1, TOP + 1))
    assert (min(sol(b)) >= 0) == (b <= 1)

ALT = ("Four curves through the dots of four solutions, all from the height 1 at x = 0. One stays at 1, one falls to "
       "one half, one falls to 0 and is marked as the minimal one, and one falls below 0.")


@figure("p4-drift-minimal", size=(FULL, 2.2), aspect="auto", alt=ALT)
def minimal(c):
    c.axes(0, TOP, -0.35, 1.05, xlabel="x", ylabel="", xticks=[5, 10], yticks=[0.5, 1], over=0.08, origin=(0, 0))
    for b, col in CURVES.items():
        h = sol(b)
        pts = [(float(x), h[x]) for x in range(TOP + 1)]
        c.curve(pts, color=col, width=1.0 if b == 1 else 0.6, dash="dashed" if b > 1 else "solid")
        for p in pts:
            c.point(p, color=col, r=1.6 if b == 1 else 1.1)
    c.label((TOP, 1), r"B = 0", pos="below left", color="series3", size="footnotesize")
    c.label((TOP, 0.5), r"B = \frac12", pos="above left", color="series2", size="footnotesize")
    c.label((3.6, 0.28), r"B = 1, \ \text{minimal}", pos="right", color="series1", size="footnotesize")
    c.label((TOP, -0.3), r"B = 1.3", pos="above left", color="muted", size="footnotesize")
