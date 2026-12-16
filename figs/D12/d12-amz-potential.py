"""D12, Chapter 1, fig:amz-potential. Actual cost, amortized cost and potential for appends and deletes.

The dynamic array doubles its block when an append finds it full and halves it when a delete leaves fewer than a
quarter of the places in use. Its potential is Phi = max(2n - c, c/2 - n) for n items and capacity c. The sequence is
9 appends, 7 deletes and 7 appends. The bars are the actual costs, the dots the amortized costs (actual cost plus the
change of Phi), and the line is Phi after each operation. The program checks that Phi >= 0, that each amortized cost
is at most 3, and that the sum of the actual costs equals the sum of the amortized costs minus the final Phi
(Theorem amz-potential-method, Proposition amz-shrinking-array).
"""

from mhb.figlib import FULL, figure, tint

OPS = "A" * 9 + "D" * 7 + "A" * 7
n = cap = 0


def phi(n, c):
    return max(2 * n - c, c / 2 - n)


ACT, AMO, PHI = [], [], []
for op in OPS:
    before = phi(n, cap)
    if op == "A":
        k = 1
        if n == cap:
            k += n
            cap = max(1, 2 * cap)
        n += 1
    else:
        n -= 1
        k = 1
        if 4 * n < cap:
            k += n
            cap //= 2
    ACT.append(k)
    PHI.append(phi(n, cap))
    AMO.append(k + PHI[-1] - before)
assert min(PHI) >= 0 and max(AMO) <= 3
assert abs(sum(ACT) - (sum(AMO) - PHI[-1])) < 1e-9
assert ACT[14] == 4 and ACT[22] == 9 and sum(ACT) == 49 and (n, cap) == (9, 16) and min(AMO) == -1

M = len(OPS)
ALT = ("Bars over the 23 operations: 9 appends, 7 deletes, then 7 appends. Most bars have height 1; the appends 2, 3, "
       "5 and 9 cost 2, 3, 5 and 9, the delete that halves the block costs 4, and the last append, which doubles "
       "it, costs 9. Dots mark the amortized costs, from -1 to 3. A line shows the potential: it climbs before each "
       "costly operation and drops at it.")


@figure("d12-amz-potential", size=(FULL, 2.3), alt=ALT, aspect="auto")
def potential(c):
    c.axes(0, M + 1, -1.3, 9.5, xlabel="", ylabel="", xticks=[1, 5, 9, 16, 23], yticks=[-1, 1, 3, 5, 7, 9],
           over=0.3)
    c.region([(9.5, -1.3), (16.5, -1.3), (16.5, 9.5), (9.5, 9.5)], color="muted", k=0.9)
    for i, k in enumerate(ACT, start=1):
        c.polygon([(i - 0.35, 0), (i + 0.35, 0), (i + 0.35, k), (i - 0.35, k)], fill=tint("series1", 0.7),
                  color=None)
    c.path([(i, p) for i, p in enumerate(PHI, start=1)], color="series2", width=0.9, dash="dashed")
    for i, a in enumerate(AMO, start=1):
        c.point((i, a), color="series3", r=1.6)
    c.segment((0, 3), (M + 1, 3), color="muted", width=0.4, dash="dotted")
    c.text((5, 9.4), "appends", pos="center", size="scriptsize", color="muted")
    c.text((13, 9.4), "deletes", pos="center", size="scriptsize", color="muted")
    c.text((20, 9.4), "appends", pos="center", size="scriptsize", color="muted")
    c.text((20, 7.2), "actual cost", pos="center", size="scriptsize", color="series1")
    c.label((M + 0.6, PHI[-1]), r"\Phi", pos="right", color="series2")
    c.text((M + 1.2, 3), "amortized", pos="right", size="scriptsize", color="series3")
