"""N1, Chapter 10, fig:ri-riemann-sum-tags. Four Riemann sums of one function for one partition, with four choices of tags.

The function f(x) = 0.6 + 1.2 x - 0.35 x^2 on [0, 3] with five equal pieces of width 0.6. Each rectangle has the
height f(t_k) at its tag t_k, the dot on the graph. The tags are the left ends, the right ends, the midpoints, and
points at the fractions 0.15, 0.8, 0.45, 0.9, 0.3 of the pieces. The integral is 4.05, and the four sums are 3.8520,
4.1220, 4.0815 and 3.9950 to four places. The program computes them with fractions and checks that each lies between
the lower and the upper sum.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure, style


def f(x):
    return Fr(3, 5) + Fr(6, 5) * x - Fr(7, 20) * x * x


N, H = 5, Fr(3, 5)
XS = [k * H for k in range(N + 1)]
TAGS = {
    "left ends": [Fr(0)] * N,
    "right ends": [Fr(1)] * N,
    "midpoints": [Fr(1, 2)] * N,
    "other tags": [Fr(3, 20), Fr(4, 5), Fr(9, 20), Fr(9, 10), Fr(3, 10)],
}
VERTEX = Fr(12, 7)


def ext(lo, hi):
    vals = [f(lo), f(hi)] + ([f(VERTEX)] if lo < VERTEX < hi else [])
    return min(vals), max(vals)


L = sum(ext(XS[k], XS[k + 1])[0] * H for k in range(N))
U = sum(ext(XS[k], XS[k + 1])[1] * H for k in range(N))
SUMS = {}
for name, th in TAGS.items():
    s = sum(f(XS[k] + th[k] * H) * H for k in range(N))
    assert L <= s <= U
    SUMS[name] = s
assert 3 * Fr(3, 5) + Fr(3, 5) * 9 - Fr(7, 60) * 27 == Fr(81, 20)
assert [round(float(s), 4) for s in SUMS.values()] == [3.852, 4.122, 4.0815, 3.995]


def panel(c, th):
    c.axes(0, 3.2, 0, 1.85, xlabel="x", ylabel="", xticks=[float(x) for x in XS], xticklabels=["0", "", "", "", "", "3"], yticks=[1])
    for k in range(N):
        t = XS[k] + th[k] * H
        h = float(f(t))
        x0, x1 = float(XS[k]), float(XS[k + 1])
        c.region([(x0, 0), (x1, 0), (x1, h), (x0, h)], k=0.72, edge="ink", width=style.CONSTR)
        c.segment((float(t), 0), (float(t), h), color="muted", width=style.CONSTR, dash="dotted")
        c.point((float(t), h), r=1.5)
    c.function(lambda x: float(f(x)), 0, 3.05)


@figure("n1-riemann-sum-tags", size=(FULL, 3.2), panels=4, cols=2, aspect="auto", alt="Four copies of a hump-shaped curve over five equal strips. In each copy every strip carries a rectangle whose top passes through a dot on the curve: at the left end, at the right end, at the middle, and at scattered points of the strips.")
def tags(a, b, c, d):
    for cv, (name, th) in zip((a, b, c, d), TAGS.items()):
        panel(cv, th)
        cv.caption = f"{name}: {float(SUMS[name]):.4f}"
