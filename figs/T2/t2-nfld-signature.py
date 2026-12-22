"""T2, Chapter 1, fig:nfld-signature. The graphs of x^3 - 2 and of x^3 - 3x + 1 with their real roots.

The program finds the real roots by sign changes and bisection, and checks their number with the discriminant
-4p^3 - 27q^2 of x^3 + px + q: -108 < 0 gives one real root, and 81 > 0 gives three.
"""

from mhb.figlib import FULL, figure

CUBICS = [(0, -2, 1), (-3, 1, 3)]
A, B, H = -2.15, 2.15, 4.6


def roots(p, q):
    f = lambda x: x ** 3 + p * x + q
    out = []
    n = 401
    xs = [-3 + 6 * (i + 0.5) / n for i in range(n)]
    for u, v in zip(xs, xs[1:]):
        if f(u) * f(v) < 0:
            for _ in range(60):
                m = (u + v) / 2
                u, v = (u, m) if f(u) * f(m) <= 0 else (m, v)
            out.append((u + v) / 2)
    return out


for p, q, k in CUBICS:
    assert len(roots(p, q)) == k and (-4 * p ** 3 - 27 * q ** 2 > 0) == (k == 3)

ALT = ("Two graphs of cubic polynomials. Left: x^3 - 2 rises all the time and meets the x-axis once, at 1.26. Right: "
       "x^3 - 3x + 1 rises, falls and rises, and it meets the x-axis three times, near -1.88, 0.35 and 1.53.")


@figure("t2-nfld-signature", size=(FULL, 2.5), panels=2, aspect="auto", alt=ALT)
def plot(*cs):
    for c, (p, q, _), name in zip(cs, CUBICS, ("$x^3 - 2$", "$x^3 - 3x + 1$")):
        c.axes(-2, 2, -4, 4, xlabel="x", ylabel="y", xticks=[-1, 1, 2], yticks=[-4, 4], over=0.3, grid=False)
        xs = [A + (B - A) * i / 400 for i in range(401)]
        c.curve([(x, y) for x in xs for y in [x ** 3 + p * x + q] if abs(y) <= H])
        for r in roots(p, q):
            c.point((r, 0), color="accent", hollow=True, r=2.0)
        c.caption = name
