"""C23, Chapter 2, fig:lvco-times. The logarithms u_i = ln x_i of the solution of the May-Leonard system with
alpha = 1.4 and beta = 0.8 from (0.3, 0.2, 0.1), against t, from the flow u_i' = 1 - e^{u_i} - alpha e^{u_{i+1}}
- beta e^{u_{i+2}}.

The program integrates the flow with the Runge-Kutta method of order four and the step 1/1000 up to t = 400, as
the text does. It checks the lengths 9.701, 14.001, 19.066, 28.009, 45.640 of the first five visits of the table,
a visit to e_i being a time interval with x_i > 1/2, and the smallest ln x_j at the end of each of them.
"""

import math

from mhb.figlib import FULL, figure

H = 0.001
AL, BE = 1.4, 0.8
HALF_LOG = math.log(0.5)


def F(u):
    e = [math.exp(v) for v in u]
    return [1 - e[i] - AL * e[(i + 1) % 3] - BE * e[(i + 2) % 3] for i in range(3)]


def solve(tmax):
    u = [math.log(0.3), math.log(0.2), math.log(0.1)]
    out = [(0.0, u)]
    for k in range(int(round(tmax / H))):
        k1 = F(u)
        k2 = F([a + H / 2 * b for a, b in zip(u, k1)])
        k3 = F([a + H / 2 * b for a, b in zip(u, k2)])
        k4 = F([a + H * b for a, b in zip(u, k3)])
        u = [a + H / 6 * (b + 2 * c + 2 * d + e) for a, b, c, d, e in zip(u, k1, k2, k3, k4)]
        out.append(((k + 1) * H, u))
    return out


SOL = solve(400)
VISITS, who, start = [], None, 0.0
for t, u in SOL:
    now = next((i for i in range(3) if u[i] > HALF_LOG), None)
    if now != who:
        if who is not None:
            VISITS.append((t - start, min(u)))
        who, start = now, t
for (length, low), (want, depth) in zip(VISITS, ((9.701, -2.42), (14.001, -3.43), (19.066, -5.24), (28.009, -8.77),
                                                 (45.640, -15.8))):
    assert abs(length - want) < 2e-3, (length, want)
    assert abs(low - depth) < 0.06, (low, depth)
assert len(VISITS) == 7, len(VISITS)
LOW = min(min(u) for _, u in SOL)
assert -60 < LOW < -58
PTS = SOL[::200]

ALT = ("Time t across from 0 to 400 and ln x up from -60 to 0. Three curves, one for each species. In turn each curve "
       "stays near 0 for a while, the stays growing longer: the last ones last about 80 and 150 time units. Between "
       "its stays each curve falls in a straight slope to a minimum and rises again, and the minima get deeper, "
       "down to about -58.")


@figure("c23-lvco-times", size=(FULL, 2.4), aspect="auto", alt=ALT)
def times(c):
    c.axes(0, 400, -60, 0, xlabel="t", ylabel="\\ln x", xticks=[100, 200, 300, 400], yticks=[-40, -20, 0],
           origin=(0, -60), over=12)
    for i, col in enumerate(("series1", "series2", "series3")):
        c.curve([(t, u[i]) for t, u in PTS], color=col)
    for i, col, (t0, y0) in zip(range(3), ("series1", "series2", "series3"), ((300, -27), (128, -17), (210, -33))):
        c.label((t0, y0), "\\ln x_%d" % (i + 1), pos=("right", "left", "below")[i], size="footnotesize", color=col)
