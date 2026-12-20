"""C4, Chapter 7, fig:nest-restart. Nesterov's method with adaptive restart.

The run of fig:nest-ripples, Nesterov's method with L = 100 on f(x, y) = (x^2 + 100 y^2)/2 from (1, 1), now with the
restart of alg:nest-restart: when f(x_{k+1}) > f(x_k), set t = 1 and y = x_{k+1}. The restarts happen at
k = 37, 75, 113, 151, 189, 227 and 265, every 38 steps, and f(x_300) ~ 5.1e-27 against 2.1e-6 without restart
(TestRateAndRestart). On the logarithmic scale the values with restart form a staircase close to a straight line, a linear rate
of about 10^{-0.086} per step from k = 38 to k = 300; gradient descent with the step 1/100 has 10^{-0.0087} per step.
The program runs both versions and checks these numbers."""

import math

from mhb.figlib import WIDE, figure

KAP, K = 100.0, 300


def f(x):
    return (x[0] ** 2 + KAP * x[1] ** 2) / 2


def run(restart):
    x, y, t = [1.0, 1.0], [1.0, 1.0], 1.0
    fs, rs = [f(x)], []
    for k in range(K):
        nx = [y[0] - y[0] / KAP, y[1] - y[1]]
        if restart and f(nx) > fs[-1]:
            rs.append(k)
            t, y = 1.0, nx[:]
        else:
            tn = (1 + math.sqrt(1 + 4 * t * t)) / 2
            y = [nx[i] + (t - 1) / tn * (nx[i] - x[i]) for i in range(2)]
            t = tn
        x = nx
        fs.append(f(x))
    return fs, rs


PLAIN, _ = run(False)
FR, RS = run(True)
assert RS == [37, 75, 113, 151, 189, 227, 265]
assert abs(FR[300] / 5.144e-27 - 1) < 1e-3 and abs(PLAIN[300] / 2.127e-6 - 1) < 1e-3
assert abs((math.log10(FR[300]) - math.log10(FR[38])) / 262 + 0.0864) < 1e-3
Y0, Y1 = -28.0, 2.0

ALT = ("A plot of values on a logarithmic scale, from 10^-28 to 100, against k from 0 to 300. The values of "
       "Nesterov's method with restart fall in a staircase along a straight line to about 10^-26 at k = 300; "
       "each of the seven steps of the staircase ends at a restart, marked by a dot. A dotted curve, the method without restart, stays above 10^-9 "
       "and ends near 10^-6.")


@figure("c4-nest-restart", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def restart(c):
    c.view(-12, 325, Y0 - 2.4, Y1 + 1.2)
    c.axes(0, K, Y0, Y1, xlabel="k", ylabel="", origin=(0, Y0), zero="",
           xticks=[0, 100, 200, 300], yticks=[-25, -20, -15, -10, -5, 0],
           yticklabels=["10^{-25}", "10^{-20}", "10^{-15}", "10^{-10}", "10^{-5}", "1"])
    c.polyline([(k, math.log10(PLAIN[k])) for k in range(K + 1)], color="muted", width=0.8, dash="dotted")
    c.polyline([(k, math.log10(FR[k])) for k in range(K + 1)], color="series1", width=1.1)
    for k in RS:
        c.point((k + 1, math.log10(FR[k + 1])), color="series2", r=1.4)
    c.label((200, math.log10(PLAIN[200])), r"\text{no restart}", pos="above right", color="muted")
    c.label((150, math.log10(FR[150])), r"\text{restart}", pos="below left", color="series1")
