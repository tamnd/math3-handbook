"""C23, Chapter 2, fig:lvco-four-cases. Phase portraits of two competitors x' = x(1 - x - a y), y' = y(1 - y - b x)
with rho = 1, for the four pairs (a, b) of ex:lvco-four-cases.

The program integrates with the Runge-Kutta method of order four and the step 1/100, as examples/C23/competition
does. It checks the states at t = 50 from (0.2, 0.3) that the table of the example gives, and the two starts
(0.3, 0.29) and (0.3, 0.31) on either side of the diagonal in the last case.
"""

from mhb.figlib import FULL, figure

H = 0.01
CASES = ((0.5, 1.5), (1.5, 0.5), (0.5, 0.5), (1.5, 1.5))
STARTS = ((0.2, 0.3), (0.05, 1.9), (1.9, 0.05), (1.9, 1.9), (0.05, 0.6), (0.6, 0.05), (1.0, 1.9), (1.9, 1.0))


def field(a, b):
    return lambda x, y: (x * (1 - x - a * y), y * (1 - y - b * x))


def solve(a, b, p, tmax):
    F = field(a, b)
    x, y = p
    pts = [(x, y)]
    for _ in range(int(round(tmax / H))):
        k1 = F(x, y)
        k2 = F(x + H / 2 * k1[0], y + H / 2 * k1[1])
        k3 = F(x + H / 2 * k2[0], y + H / 2 * k2[1])
        k4 = F(x + H * k3[0], y + H * k3[1])
        x += H / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        y += H / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        pts.append((x, y))
    return pts


WANT = {(0.5, 1.5): (1.0, 0.0), (1.5, 0.5): (0.0, 1.0), (0.5, 0.5): (2 / 3, 2 / 3), (1.5, 1.5): (0.0, 1.0)}
for ab, end in WANT.items():
    got = solve(*ab, (0.2, 0.3), 50)[-1]
    assert abs(got[0] - end[0]) < 5e-6 and abs(got[1] - end[1]) < 5e-6, (ab, got)
assert solve(1.5, 1.5, (0.3, 0.29), 50)[-1][0] > 0.99999
assert solve(1.5, 1.5, (0.3, 0.31), 50)[-1][1] > 0.99999

ALT = ("Four square panels with x across and y up, both from 0 to 2. Each panel has two straight lines, the sets where "
       "x' = 0 and y' = 0, and solution curves. In panel a the lines do not cross in the open quadrant and all curves "
       "go to the point (1, 0). In panel b all curves go to (0, 1). In panel c the lines cross at (2/3, 2/3) and all "
       "curves go to that point. In panel d the lines cross at the saddle (0.4, 0.4); a dashed diagonal through it "
       "divides the curves that go to (1, 0) from the curves that go to (0, 1).")


@figure("c23-lvco-four-cases", size=(FULL, 3.6), panels=4, cols=2, aspect="equal", alt=ALT)
def four(*cs):
    for c, (a, b) in zip(cs, CASES):
        c.axes(0, 2, 0, 2, xlabel="x", ylabel="y", xticks=[1, 2], yticks=[1, 2], over=0.2)
        c.segment((1, 0), (0, 1 / a), color="series1")
        c.segment((0, 1), (1 / b, 0), color="series2")
        if a == b == 1.5:
            c.segment((0, 0), (2, 2), dash="dashed", color="muted")
            starts = STARTS + ((0.3, 0.27), (0.27, 0.3), (1.6, 1.7), (1.7, 1.6))
        else:
            starts = STARTS
        for p in starts:
            pts = solve(a, b, p, 30)
            c.curve(pts[::5], color="ink")
        for q in ((0, 0), (1, 0), (0, 1)):
            c.point(q)
        if a == b:
            e = (1 - a) / (1 - a * b)
            c.point((e, e), hollow=(a > 1))
