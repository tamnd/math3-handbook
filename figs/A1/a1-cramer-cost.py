"""A1, Chapter 7, fig:cramer-cost. Measured time of three methods for A x = b, on scales of powers.

The methods are Cofactor (the recursive expansion of det A of alg:det-cofactor, the determinant only), Cramer
(alg:cramer, n + 1 determinants by elimination) and Solve (elimination with partial pivoting and back substitution)
of examples/A1/det, on random n by n matrices. The data are the times of
`go test -run '^$' -bench . -cpu 1 -count 3 ./A1/det` on server3 (an AMD EPYC at 2.0 GHz, a shared machine with load
near 28), on 2026-12-14, in nanoseconds per call. The method: each point is the best of the three runs; the dashed
lines through the last points have the slopes of n^4 and n^3; the program checks the claims of the text and the
caption on these numbers.
"""

import math

from mhb.figlib import figure, style

COF_N = [2, 4, 6, 8, 10, 11]
COF = [[365.4, 369.6, 377.9], [10452, 10247, 10428], [330734, 475963, 401650], [16344725, 26766301, 18361213],
       [2156745491, 2005142876, 1689632942], [20177010172, 21434552315, 22584932317]]
NS = [2, 4, 8, 16, 32, 64, 128, 256]
CRAMER = [[1832, 1913, 2521], [6239, 6261, 7788], [28829, 27989, 26466], [169031, 190675, 177701],
          [1613530, 1585598, 1643552], [21113665, 18978260, 19767464], [252243923, 261158394, 336040775],
          [4245471139, 4131743654, 4386188438]]
SOLVE = [[579.0, 680.5, 564.4], [1201, 1214, 915.1], [3175, 2545, 2620], [9917, 13468, 9122],
         [45871, 49780, 56418], [368104, 275535, 348105], [2356872, 2384446, 2382617],
         [16008261, 18027496, 15866808]]
BEST = {k: [min(t) * 1e-9 for t in v] for k, v in (("cof", COF), ("cramer", CRAMER), ("solve", SOLVE))}
cof, cr, so = BEST["cof"], BEST["cramer"], BEST["solve"]
assert 15 < cof[-1] < 25                                   # 20 seconds for one determinant of size 11
assert 9 < cof[-1] / cof[-2] < 13                          # a step from 10 to 11 multiplies the time by about 11
assert 6 < cof[-1] * 12 * 13 * 14 * 15 / 86400 < 9          # so n = 15 would take about a week
assert 250 < cr[-1] / so[-1] < 270                         # Cramer is about 260 times slower at n = 256
assert 14 < cr[-1] / cr[-2] < 18 and 5 < so[-1] / so[-2] < 9   # doubling n: about 2^4 and at most 2^3
L2 = math.log10(2)


def xy(n, t):
    return (math.log2(n), math.log10(t))


ALT = ("Log scales: n from 2 to 256, doubling, across; seconds from 10 to the minus 7 up to 10. The cofactors, n "
       "factorial, curve shoots up to about 20 at n = 11. Cramer climbs to about 4 at n = 256, elimination to about "
       "0.015. Dashed lines are marked n to the 4 and n cubed.")


@figure("a1-cramer-cost", size=(4.8, 2.6), aspect="auto", alt=ALT)
def cramer_cost(c):
    c.axes(1, 8.2, -7, 1.6, xlabel="n", ylabel="", xticks=list(range(1, 9)),
           xticklabels=[str(2 ** k) for k in range(1, 9)], yticks=list(range(-7, 2)),
           yticklabels=[rf"$10^{{{k}}}$" if k else "1" for k in range(-7, 2)], grid=True, origin=(1, -7), zero="")
    c.text((1, 2.15), "seconds", pos="right", size="footnotesize")
    series = (("cof", COF_N, "accent", "cofactors, $n!$"), ("cramer", NS, "ink", "Cramer"),
              ("solve", NS, "muted", "elimination"))
    for key, ns, color, words in series:
        pts = [xy(n, t) for n, t in zip(ns, BEST[key], strict=True)]
        c.polyline(pts, color=color, width=style.CURVE if color == "accent" else style.VECTOR)
        for p in pts:
            c.point(p, color=color, r=1.6)
        last = pts[-1]
        c.text((last[0] + 0.12, last[1]), words, pos="right", color=color, size="footnotesize")
    for key, k, name in (("cramer", 4, "n^4"), ("solve", 3, "n^3")):
        x1, y1 = xy(NS[-1], BEST[key][-1])
        x0, xm = 3.0, 5.5
        y0, ym = y1 - k * L2 * (x1 - x0), y1 - k * L2 * (x1 - xm)
        c.segment((x0, y0), (x1, y1), color="muted", width=style.CTRL, dash="dashed")
        c.label((xm, ym), name, pos="below right", size="footnotesize", color="muted")
