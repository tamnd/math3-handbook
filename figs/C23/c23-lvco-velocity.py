"""C23, Chapter 2, fig:lvco-velocity. The velocity (x', y') of the solution of x' = x(1 - x - y/2),
y' = y(1 - y - x/2) from (0.1, 0.9), drawn in the plane of the velocity, as in ex:lvco-velocity.

The program integrates with the Runge-Kutta method of order four and the step 1/1000. It checks the numbers of the
example: the velocity (0.045, 0.045) at the start, the one turn of y' at t = 1.088 with (x, y) = (0.1571, 0.9214) and
x' = 0.0601, the state (0.6233, 0.7055) at t = 10, and that the velocity stays in Q_4 after the turn.
"""

from mhb.figlib import WIDE, figure

H = 0.001


def F(x, y):
    return (x * (1 - x - 0.5 * y), y * (1 - y - 0.5 * x))


def solve(p, tmax):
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


SOL = solve((0.1, 0.9), 40)
VEL = [F(*p) for p in SOL]
assert abs(VEL[0][0] - 0.045) < 1e-12 and abs(VEL[0][1] - 0.045) < 1e-12
TURN = next(k for k, v in enumerate(VEL) if v[1] < 0)
assert abs(TURN * H - 1.088) < 1e-9, TURN
assert abs(SOL[TURN][0] - 0.1571) < 5e-5 and abs(SOL[TURN][1] - 0.9214) < 5e-5
assert abs(VEL[TURN][0] - 0.0601) < 5e-5
assert abs(SOL[10000][0] - 0.6233) < 5e-5 and abs(SOL[10000][1] - 0.7055) < 5e-5
assert all(v[0] > 0 and v[1] < 0 for v in VEL[TURN:])
LOW = min(v[1] for v in VEL)
assert -0.035 < LOW < -0.034

ALT = ("Axes v1 across from 0 to 0.08 and v2 up from -0.04 to 0.05. A curve starts at the point (0.045, 0.045) in the "
       "first quadrant, moves right and down, crosses the v1 axis once near v1 = 0.06, dips to about v2 = -0.034, "
       "and then returns to the origin from below, staying in the fourth quadrant.")


@figure("c23-lvco-velocity", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def velocity(c):
    c.axes(0, 0.08, -0.04, 0.05, xlabel="v_1", ylabel="v_2", xticks=[0.02, 0.04, 0.06, 0.08],
           yticks=[-0.04, -0.02, 0.02, 0.04], over=0.006)
    c.curve(VEL[::20], color="series1")
    c.point(VEL[0], label="t = 0", pos="left")
    c.point(VEL[TURN], label="t = 1.088", pos="above right")
    c.label((0.07, 0.035), "Q_1", pos="center", size="footnotesize")
    c.label((0.045, -0.012), "Q_4", pos="center", size="footnotesize")
