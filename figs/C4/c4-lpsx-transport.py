"""C4, Chapter 5, fig:lpsx-transport. A transportation problem with two plants and three markets.

The plants supply 30 and 40 units, the markets demand 20, 25 and 25, and the cost of a unit on each route is
[[4, 6, 9], [5, 3, 7]]. The program writes the problem in standard form (six route variables, two supply rows and
three demand rows, one of them redundant since the supplies and the demands both add up to 70) and solves it by the
two-phase method of _c4lp. It checks the optimal shipments x11 = 20, x13 = 10, x22 = 25, x23 = 15 with the cost 350.
It also checks the dual prices of the text, w = (0, 2) at the plants and v = (4, 5, 9) at the markets: v_j - w_i <=
c_ij on every route, with equality on the four routes in use, and sum v_j d_j - sum w_i s_i = 430 - 80 = 350."""

from _c4lp import two_phase
from mhb.figlib import WIDE, figure

S, D = [30, 40], [20, 25, 25]
COST = [[4, 6, 9], [5, 3, 7]]
A = [[1 if k // 3 == i else 0 for k in range(6)] for i in range(2)]
A += [[1 if k % 3 == j else 0 for k in range(6)] for j in range(3)]
ST, T, _ = two_phase(A, S + D, [COST[k // 3][k % 3] for k in range(6)])
FLOW = [[T.point()[3 * i + j] for j in range(3)] for i in range(2)]
assert ST == "optimal" and T.value() == 350 and FLOW == [[20, 0, 10], [0, 25, 15]]
W, V = [0, 2], [4, 5, 9]
for i in range(2):
    for j in range(3):
        assert V[j] - W[i] <= COST[i][j] and (FLOW[i][j] == 0 or V[j] - W[i] == COST[i][j])
assert sum(v * d for v, d in zip(V, D)) - sum(w * s for w, s in zip(W, S)) == 350

PL = [(0, 1.8), (0, 0.2)]
MK = [(4, 2.0), (4, 1.0), (4, 0.0)]

ALT = ("Two plants on the left with supplies 30 and 40, and three markets on the right with demands 20, 25 and 25, "
       "joined by six routes. Each route carries its unit cost near the plant end. The four routes used at the "
       "optimum are thick accent lines with their shipments 20, 10, 25 and 15 near the market end; the other two "
       "routes are thin grey lines. The total cost is 350.")


@figure("c4-lpsx-transport", size=(WIDE, 2.2), alt=ALT)
def transport(c):
    for i, p in enumerate(PL):
        for j, q in enumerate(MK):
            used = FLOW[i][j] > 0
            c.segment(p, q, color="accent" if used else "muted", width=1.2 if used else 0.5)
            t = 0.25
            c.label((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), str(COST[i][j]), pos="center",
                    size="footnotesize", halo=True, color="ink" if used else "muted")
            if used:
                t = 0.78
                c.label((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])), str(FLOW[i][j]), pos="center",
                        size="footnotesize", halo=True, color="accent")
    c.text((1.0, 2.45), "unit cost", pos="center", size="footnotesize")
    c.text((3.1, 2.45), "shipment", pos="center", size="footnotesize", color="accent")
    for i, p in enumerate(PL):
        c.point(p, r=2.4)
        c.text(p, f"plant {i + 1}: {S[i]}", pos="left", size="footnotesize", gap=5)
    for j, q in enumerate(MK):
        c.point(q, r=2.4)
        c.text(q, f"market {j + 1}: {D[j]}", pos="right", size="footnotesize", gap=5)
