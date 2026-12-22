"""P4, Chapter 7, fig:renw-little. The arrival and departure staircases of a queue with one server over two cycles.

The arrival and service times are chosen by hand. The customers are served in the order of arrival, so that customer i
leaves at D_i = max(A_i, D_(i-1)) + (service time). The program checks that the area between the staircases is the
sum of the times W_i in the system, and that the system is empty between the two cycles.
"""

from mhb.figlib import FULL, figure

A = [0.0, 1.0, 1.8, 3.5, 6.6, 7.4, 8.0]
SERVICE = [1.6, 1.4, 1.2, 1.1, 1.2, 1.5, 1.1]
D = []
for x, s in zip(A, SERVICE):
    D.append(max(x, D[-1] if D else 0.0) + s)
END = 11.4
assert D[3] < A[4] and D[6] < END and D == sorted(D)


def q(t):
    return sum(x <= t for x in A) - sum(x <= t for x in D)


GRID = 11400
AREA = sum(q((i + 0.5) * END / GRID) for i in range(GRID)) * END / GRID
assert abs(AREA - sum(y - x for x, y in zip(A, D))) < 0.01
T, ROW = 2.3, 3
assert q(T) == 2


def stairs(times):
    pts, n = [(0.0, 0)], 0
    for t in times:
        pts += [(t, n), (t, n + 1)]
        n += 1
    return pts + [(END, n)]


ALT = ("Two staircases that rise from 0 to 7 over the time from 0 to 11.4. The upper one counts the arrivals and the "
       "lower one the departures. The area between them is shaded in two pieces, one for each cycle, and the "
       "staircases meet between the pieces. A dark column at the time t has the height Q_t, and a dark row has the length W_4.")


@figure("p4-renw-little", size=(FULL, 2.5), aspect="auto", alt=ALT)
def little(c):
    c.axes(0, END, 0, 7, xlabel="", ylabel="", xticks=[T, A[4]], xticklabels=["t", "S_1"], yticks=[4, 7], over=0.3)
    for i, (x, y) in enumerate(zip(A, D)):
        c.region([(x, i), (y, i), (y, i + 1), (x, i + 1)], color="series1", k=0.82)
    c.region([(A[ROW], ROW), (D[ROW], ROW), (D[ROW], ROW + 1), (A[ROW], ROW + 1)], color="series2", k=0.55)
    c.region([(T - 0.06, 1), (T + 0.06, 1), (T + 0.06, 3), (T - 0.06, 3)], color="series3", k=0.3)
    c.curve(stairs(A), color="series1", width=1.1)
    c.curve(stairs(D), color="ink", width=1.1)
    c.path([(T, 0), (T, 1)], color="muted", width=0.5, dash="dashed")
    c.path([(A[4], 0), (A[4], 4)], color="muted", width=0.5, dash="dashed")
    c.label((T + 0.06, 2.5), "Q_t", pos="right", size="footnotesize")
    c.label(((A[ROW] + D[ROW]) / 2, ROW + 0.5), f"W_{ROW + 1}", pos="center", size="footnotesize")
    c.label((1.8, 3), "arrivals", pos="above left", size="footnotesize", color="series1", math=False, gap=3)
    c.label((D[2], 2), "departures", pos="below right", size="footnotesize", math=False, gap=3)
