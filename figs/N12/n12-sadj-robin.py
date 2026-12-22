"""N12, Chapter 2, fig:sadj-robin. The first three Robin eigenvalues of -d^2/dx^2 on (0, 1) against arctan h.

The condition is u'(0) = h u(0), u'(1) = -h u(1). The problem is symmetric about x = 1/2, so the eigenfunctions are
even or odd about 1/2; the even ones solve FE = 0 and the odd ones FO = 0 below, as in the Go program
examples/N12/extensions. By Sturm's oscillation theorem the parities alternate, so lambda_1 and lambda_3 are the
first two even roots and lambda_2 the first odd root. The program checks the table of the chapter at h = 100,
the Neumann values at h = 0, and that each branch increases with h.
"""

import math

from mhb.figlib import figure

PI2 = math.pi ** 2


def fe(lam, h):
    if lam > 0:
        k = math.sqrt(lam)
        return k * math.sin(k / 2) - h * math.cos(k / 2)
    if lam < 0:
        k = math.sqrt(-lam)
        return -k * math.sinh(k / 2) - h * math.cosh(k / 2)
    return -h


def fo(lam, h):
    if lam > 0:
        k = math.sqrt(lam)
        return math.cos(k / 2) + h * math.sin(k / 2) / k
    if lam < 0:
        k = math.sqrt(-lam)
        return math.cosh(k / 2) + h * math.sinh(k / 2) / k
    return 1 + h / 2


def roots(f, a, b, step, n):
    """The first n roots of f in [a, b], by a scan with the given step and bisection."""
    out = []
    x, fa = a, f(a)
    while x < b and len(out) < n:
        y = x + step
        fb = f(y)
        if fa == 0:
            out.append(x)
        elif fa * fb < 0:
            lo, hi, flo = x, y, fa
            while hi - lo > 1e-11:
                mid = (lo + hi) / 2
                fm = f(mid)
                if flo * fm <= 0:
                    hi = mid
                else:
                    lo, flo = mid, fm
            out.append((lo + hi) / 2)
        x, fa = y, fb
    return out


def branches(h):
    lo = -(abs(h) + 2) ** 2 if h < 0 else -1.0
    step = 0.05 if h > -3 else max(0.05, abs(h) / 40)
    e = roots(lambda l: fe(l, h), lo, 120.0, step, 2)
    o = roots(lambda l: fo(l, h), lo, 120.0, step, 1)
    return e[0], o[0], e[1]


assert [round(v, 4) for v in branches(100.0)] == [9.4865, 37.9473, 85.3867]
assert [round(v, 4) for v in branches(-10.0)] == [-100.0181, -99.9818, 15.0716]
assert all(abs(a - b) < 1e-6 for a, b in zip(branches(0.0), (0.0, PI2, 4 * PI2)))

TS = [-1.555 + 3.12 * j / 156 for j in range(157)]
DATA = [branches(math.tan(t)) for t in TS]
for i in range(3):
    col = [d[i] for d in DATA]
    assert all(a < b for a, b in zip(col, col[1:]))
for i, d in enumerate((PI2, 4 * PI2, 9 * PI2)):
    assert 0 < d - DATA[-1][i] < 0.2 * d

Y0, Y1 = -25.0, 100.0


def clip(pts):
    """The part of a rising curve above Y0, starting at the point where it crosses Y0."""
    k = next(j for j, (_, y) in enumerate(pts) if y >= Y0)
    if k == 0:
        return pts
    (ta, ya), (tb, yb) = pts[k - 1], pts[k]
    return [(ta + (Y0 - ya) * (tb - ta) / (yb - ya), Y0)] + pts[k:]
X = math.pi / 2
ALT = ("Three increasing curves, the first three Robin eigenvalues, against arctan h from -pi/2 to pi/2. At 0, which is "
       "h = 0, they pass through the Neumann values 0, pi^2 and 4 pi^2, marked by dots. On the right they rise towards "
       "the dashed levels pi^2, 4 pi^2 and 9 pi^2, the Dirichlet values. On the left the first two fall out of the "
       "picture together, and the third comes down to near pi^2.")


@figure("n12-sadj-robin", size=(4.2, 2.8), aspect="auto", alt=ALT)
def robin(c):
    c.view(-X - 0.25, X + 0.75, Y0 - 6, Y1 + 9)
    c.axes(-X - 0.12, X, Y0, Y1, xlabel="", ylabel=r"\lambda", xticks=[-X, -X / 2, 0, X / 2, X],
           xticklabels=[r"-\tfrac{\pi}{2}", r"-\tfrac{\pi}{4}", "0", r"\tfrac{\pi}{4}", r"\tfrac{\pi}{2}"],
           yticks=[0, PI2, 4 * PI2, 9 * PI2], yticklabels=["0", r"\pi^2", r"4\pi^2", r"9\pi^2"], over=0.15,
           origin=(-X - 0.12, 0))
    for d in (PI2, 4 * PI2, 9 * PI2):
        c.helper((-X, d), (X, d))
    for i in range(3):
        c.curve(clip([(t, d[i]) for t, d in zip(TS, DATA)]))
    c.label((X + 0.15, 0), r"\arctan h", pos="right", gap=2)
    for v in (0.0, PI2, 4 * PI2):
        c.point((0, v), color="accent", r=1.6)
    for i, lab in enumerate((r"\lambda_1", r"\lambda_2", r"\lambda_3")):
        t, d = TS[118], DATA[118]
        c.label((t, d[i]), lab, pos="above left", size="scriptsize", color="accent", gap=2)
