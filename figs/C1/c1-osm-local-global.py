"""C1, Chapter 10, fig:osm-local-global. Euler's method for y' = y, y(0) = 1, with four steps of h = 0.25. Through each
Euler point (t_n, y_n) the program draws the exact solution y_n e^(t - t_n) of the equation from that point. The jump
from that curve to y_{n+1} at t_{n+1} is the error of one step, and the curves carry each jump to t = 1, where the
carried jumps add up to the global error e - y_4. The program checks this sum to 1e-15 and checks that the last
local error is smaller than its carried size at t = 1 for no step (each jump grows by e^(1 - t_{n+1}) >= 1)."""

import math

from mhb.figlib import WIDE, figure

H, N = 0.25, 4
T = [k * H for k in range(N + 1)]
Y = [(1 + H) ** k for k in range(N + 1)]
JUMP = [Y[n] * math.exp(H) - Y[n + 1] for n in range(N)]
CARRIED = [JUMP[n] * math.exp(1 - T[n + 1]) for n in range(N)]
assert abs(sum(CARRIED) - (math.e - Y[N])) < 1e-15, (sum(CARRIED), math.e - Y[N])
assert all(CARRIED[n] >= JUMP[n] for n in range(N))


def sol(y0, t0, t1, m=40):
    return [(t0 + (t1 - t0) * i / m, y0 * math.exp((t1 - t0) * i / m)) for i in range(m + 1)]


ALT = ("A plot of y against t from 0 to 1. The accent curve is the solution e^t from 1 to 2.72. The black broken line "
       "joins the five Euler points, from (0, 1) to (1, 2.44). From each Euler point a grey dashed curve, the exact "
       "solution through that point, runs on to t = 1, so the curves fan out between 2.44 and 2.72. Short vertical "
       "bars mark the jump from each curve down to the next Euler point; at t = 1 the gaps between the ends of the "
       "curves are these jumps after they have grown.")


@figure("c1-osm-local-global", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, 1.08, 0.9, 2.8, xlabel="t", ylabel="y", xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[1, 1.5, 2, 2.5],
           origin=(0, 0.9), zero="", over=0.05)
    for n in range(1, N):
        c.polyline(sol(Y[n], T[n], 1), color="muted", width=0.5, dash="dashed")
    c.polyline(sol(1, 0, 1), color="accent", width=1.2)
    c.polyline(list(zip(T, Y)), color="ink", width=0.8)
    for n in range(N):
        top = Y[n] * math.exp(H)
        c.segment((T[n + 1], Y[n + 1]), (T[n + 1], top), color="ink", width=1.6)
    for t, y in zip(T, Y):
        c.point((t, y), r=1.4)
    c.label((1, math.e), "e^t", pos="right", color="accent", size="footnotesize", gap=4)
    c.label((1, Y[N]), "y_4", pos="right", size="footnotesize", gap=4)
    c.label((0.5, Y[2]), "\\text{Euler}", pos="below right", size="footnotesize", gap=3)
