from math import log, log10

from _anpt import li, primes
from mhb.figlib import FULL, figure

N = 10 ** 6
P = primes(N)
assert len(P) == 78498
R = lambda n, x: n * log(x) / x                  # noqa: E731
top = max(range(len(P)), key=lambda i: R(i + 1, P[i]))
assert P[top] == 113 and abs(R(30, 113) - 1.2551) < 1e-4
assert abs(R(78498, N) - 1.08449) < 1e-5 and abs(78498 / li(N) - 0.99837) < 1e-5
assert all(R(i, p) > 1 for i, p in enumerate(P) if p > 17)           # the first ratio stays above 1
assert all((i + 1) / li(p) < 1 for i, p in enumerate(P) if p >= 11)  # and the second below 1
ALT = ("Two ratios against x on a logarithmic axis from 10 to one million. The upper curve, pi of x times log x over x, "
       "climbs to 1.26 near x = 113 and then comes down slowly to 1.08. The lower dashed curve, pi of x over li of x, "
       "rises from 0.8 and is almost 1 from ten thousand on. A thin line marks the height 1.")


def samples(f):
    """The points of a step function at each jump for small x, and at 300 places for larger x."""
    pts, i = [(1.0, f(4, 10))], 4
    grid = [10 ** (1 + 5 * k / 400) for k in range(1, 401)]
    for x in grid:
        while i < len(P) and P[i] <= x:
            if P[i] < 1000:
                pts += [(log10(P[i]), f(i, P[i])), (log10(P[i]), f(i + 1, P[i]))]
            i += 1
        pts.append((log10(x), f(i, x)))
    return pts


@figure("t3-anpt-ratio", size=(FULL * 0.9, 2.3), aspect="auto", alt=ALT)
def ratio(c):
    c.axes(1, 6, 0.7, 1.3, xlabel="x", ylabel="", xticks=range(1, 7), origin=(1, 0.7), over=0.1, zero="",
           xticklabels=["10"] + [f"10^{{{k}}}" for k in range(2, 7)], yticks=[0.8, 0.9, 1, 1.1, 1.2, 1.3])
    c.segment((1, 1), (6, 1), color="muted", width=0.6)
    c.curve(samples(R), width=0.9)
    c.curve(samples(lambda n, x: n / li(x)), color="ink", dash="dashed", width=0.8)
    c.label((3.3, 1.17), r"\pi(x) \log x / x", pos="above right", size="footnotesize")
    c.label((3.3, 0.96), r"\pi(x) / \operatorname{li}(x)", pos="below right", size="footnotesize")
