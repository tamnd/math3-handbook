"""C23, Chapter 2, fig:lvco-enrichment. The nullclines and solutions of the Rosenzweig-MacArthur model
x' = x(1 - x/K) - m x y/(1 + x), y' = y(m x/(1 + x) - d) with m = 2 and d = 1, for K = 2 and K = 5, as in
ex:lvco-enrichment.

The program integrates with the Runge-Kutta method of order four and the step 1/100, as examples/C23/competition
does. It checks the numbers of the text: for K = 2 the distance to E = (1, 0.5) at t = 100 is below 2e-6; for K = 5
the cycle has the least prey size 0.0465416, the largest 4.46662 and the period 15.409107 (exr:lvco-period-five),
here to the accuracy of the step and of linear interpolation at the crossings.
"""

from mhb.figlib import FULL, figure

H = 0.01
M, D = 2.0, 1.0


def field(K):
    return lambda x, y: (x * (1 - x / K) - M * x * y / (1 + x), y * (M * x / (1 + x) - D))


def solve(K, p, tmax):
    F = field(K)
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


def g(K, x):
    return (1 - x / K) * (1 + x) / M


TWO = solve(2, (0.5, 0.5), 100)
assert ((TWO[-1][0] - 1) ** 2 + (TWO[-1][1] - 0.5) ** 2) ** 0.5 < 2e-6
FIVE = solve(5, (0.5, 0.5), 300)
NEAR = solve(5, (1.05, 0.8), 300)
late = FIVE[20000:]
assert abs(min(p[0] for p in late) - 0.0465416) < 1e-4
assert abs(max(p[0] for p in late) - 4.46662) < 1e-4
ups = [k + (1 - late[k][0]) / (late[k + 1][0] - late[k][0]) for k in range(len(late) - 1)
       if late[k][0] < 1 <= late[k + 1][0]]
assert abs((ups[-1] - ups[0]) / (len(ups) - 1) * H - 15.409107) < 1e-3
assert abs(min(p[0] for p in NEAR[20000:]) - 0.0465416) < 1e-4
assert abs(max(p[0] for p in NEAR[20000:]) - 4.46662) < 1e-4
TOP = max(p[1] for p in late)
assert 2.42 < TOP < 2.43

ALT = ("Two panels with x across and y up. Left panel, K = 2: a parabola from (0, 0.5) to (2, 0), with its top at "
       "x = 0.5, and a vertical dashed line at x = 1 that meets it at E = (1, 0.5); a curve from (0.5, 0.5) circles "
       "E and spirals into it. Right panel, K = 5: a parabola from (0, 0.5) to (5, 0) with its top at x = 2, and the "
       "vertical dashed line at x = 1 left of the top; one curve from (0.5, 0.5) and one from a point near E both "
       "approach a large closed cycle that reaches x from about 0.05 to 4.47 and y up to about 2.4.")


@figure("c23-lvco-enrichment", size=(FULL, 2.4), panels=2, share=False, aspect="auto", ratios=(2, 3), alt=ALT)
def enrichment(left, right):
    left.axes(0, 2.1, 0, 0.7, xlabel="x", ylabel="y", xticks=[0.5, 1, 1.5, 2], yticks=[0.2, 0.4, 0.6], over=0.12)
    left.curve([(k / 100, g(2, k / 100)) for k in range(201)], color="series1")
    left.segment((1, 0), (1, 0.7), dash="dashed", color="series2")
    left.curve(TWO[::5], color="ink")
    left.point((0.5, 0.5))
    left.point((1, 0.5), label="E", pos="below right", halo=True)
    left.label((1.6, 0.62), "K = 2", pos="center", size="footnotesize")
    right.axes(0, 5.2, 0, 2.6, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5], yticks=[1, 2], over=0.3)
    right.curve([(k / 100, g(5, k / 100)) for k in range(501)], color="series1")
    right.segment((1, 0), (1, 2.6), dash="dashed", color="series2")
    right.curve(FIVE[::5], color="ink")
    right.curve(NEAR[::5], color="muted")
    right.point((0.5, 0.5))
    right.point((1, 0.8), label="E", pos="right", halo=True)
    right.label((4.0, 2.3), "K = 5", pos="center", size="footnotesize")
