"""N15, Chapter 12, fig:otex-suita. The two sides of Suita's inequality on the annuli with r = 0.1 and r = 0.01.

The capacity comes from eq:otex-annulus-capacity and the kernel from the series eq:berg-annulus. The program checks the
values of the table in ex:otex-annulus and the inequality at each point of the picture.
"""

import numpy as np

from mhb.figlib import figure


def capacity2(a, r):
    q = r * r
    v, n = 1 - a * a, 1.0
    for k in range(1, 40):
        v = v * (1 - q ** k * a * a) * (1 - q ** k / (a * a))
        n = n * (1 - q ** k) ** 2
    return (np.exp(np.log(a) ** 2 / np.log(1 / r)) * n / v) ** 2


def kernel(a, r):
    """pi K_A(a, a)"""
    k = np.arange(1, 4000)
    t = k / (1 - r ** (2.0 * k)) * (a ** (2.0 * k) + (r / a) ** (2.0 * k))
    return (1 / (2 * np.log(1 / r)) + t.sum()) / a ** 2


assert np.isclose(capacity2(np.sqrt(0.1), 0.1), 4.64677, atol=1e-5)
assert np.isclose(kernel(np.sqrt(0.1), 0.1), 4.66085, atol=1e-5)
assert np.isclose(capacity2(0.1, 0.01), 10.40608, atol=1e-5) and np.isclose(kernel(0.1, 0.01), 12.89817, atol=1e-5)

TOP, W, H = 1e4, 5.0, 4.2


def curves(r):
    x = np.exp(np.linspace(np.log(r * 1.004), np.log(0.997), 400))
    c, k = capacity2(x, r), np.array([kernel(v, r) for v in x])
    assert np.all(c <= k * (1 + 1e-9)) and np.all(c > 0.8 * k)
    keep = k < TOP
    f = lambda y: np.column_stack([W * (1 - np.log(x) / np.log(r)), H * np.log10(y) / 4])[keep]  # noqa: E731
    return f(c), f(k)


ALT = ("Two charts with logarithmic scales, both with a solid curve that falls from the left end, has its lowest point "
       "right of the middle and goes up at the right end. Left, for r = 0.1, a dashed curve lies on the solid one. Right, for "
       "r = 0.01, the solid curve is a little higher than the dashed one in the middle, and the two agree near both ends.")


@figure("n15-otex-suita", size=(5.05, 2.35), panels=2, share=True, alt=ALT)
def draw(a, b):
    for p, r, xs in ((a, 0.1, (0.1, 0.2, 0.5, 1)), (b, 0.01, (0.01, 0.1, 1))):
        p.view(-0.85, 6.2, -0.85, 5.1)
        p.path([(0, 0), (W + 0.4, 0)], color="ink", width=0.5, arrow="->")
        p.path([(0, 0), (0, H + 0.35)], color="ink", width=0.5, arrow="->")
        p.label((W + 0.4, 0), "|a|", pos="right", gap=2, size="footnotesize")
        for v in xs:
            q = (W * (1 - np.log(v) / np.log(r)), 0)
            p.tick(q, (0, 1))
            p.label(q, f"{v:g}", pos="below", size="footnotesize", gap=3)
        for n in range(5):
            q = (0, H * n / 4)
            p.tick(q, (1, 0))
            p.label(q, "1" if n == 0 else "10" if n == 1 else f"10^{n}", pos="left", size="footnotesize", gap=3)
        c, k = curves(r)
        p.path(k, color="accent", width=1.3)
        p.path(c, color="ink", width=1.0, dash="dashed")
    b.path([(3.0, 3.75), (3.5, 3.75)], color="accent", width=1.3)
    b.label((3.5, 3.75), r"\pi K_A", pos="right", size="footnotesize", gap=3, color="accent")
    b.path([(3.0, 3.2), (3.5, 3.2)], color="ink", width=1.0, dash="dashed")
    b.label((3.5, 3.2), "c_A^2", pos="right", size="footnotesize", gap=3)
    a.caption, b.caption = "$r = 0.1$", "$r = 0.01$"
