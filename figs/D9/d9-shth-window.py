"""D9, Chapter 8, fig:shth-window. The probability mu_p that a circle of 16 bits has a run of 4 consecutive ones,
against p, with the levels 0.1, 1/2 and 0.9, the points p_0.1, p_c and p_0.9 and the window W(0.1) between them.

The program counts the 2^16 points by their number of ones (29217 points lie in the set) and checks p_0.1 = 0.3103,
p_c = 0.5228, p_0.9 = 0.7209 and W(0.1) = 0.4106, as quoted in Section 8.3.
"""

from mhb.figlib import figure, style

N, R = 16, 4


def has_run(x):
    y = x | (x << N)
    m = (1 << R) - 1
    return any((y >> s) & m == m for s in range(N))


COUNTS = [0] * (N + 1)
for x in range(1 << N):
    if has_run(x):
        COUNTS[bin(x).count("1")] += 1
assert sum(COUNTS) == 29217 and COUNTS[4] == 16


def mu(p):
    return sum(c * p ** k * (1 - p) ** (N - k) for k, c in enumerate(COUNTS))


def root(t):
    lo, hi = 0.0, 1.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if mu(mid) < t else (lo, mid)
    return lo


P1, PC, P9 = root(0.1), root(0.5), root(0.9)
for v, w in ((P1, 0.3103), (PC, 0.5228), (P9, 0.7209), (P9 - P1, 0.4106)):
    assert abs(v - w) < 0.00005, (v, w)

ALT = ("An S-shaped curve against p from 0 to 1, for runs of 4 ones on a circle of 16 bits. Dotted lines at the "
       "heights 0.1, 0.5 and 0.9 meet the curve above the points 0.31, 0.52 and 0.72 of the p axis, which are "
       "marked. A brace under the axis spans from 0.31 to 0.72 and carries the label W of 0.1.")


@figure("d9-shth-window", size=(3.8, 2.6), aspect="auto", alt=ALT)
def window(c):
    c.axes(0, 1, 0, 1, xlabel="p", ylabel=r"\mu_p", xticks=[0, 1], yticks=[0, 0.1, 0.5, 0.9, 1], over=0.06)
    c.curve([(i / 400, mu(i / 400)) for i in range(401)], color="series1", width=style.CURVE)
    for x, y, name in ((P1, 0.1, r"p_{0.1}"), (PC, 0.5, r"p_c"), (P9, 0.9, r"p_{0.9}")):
        c.segment((0, y), (x, y), color="muted", width=style.CTRL, dash="dotted")
        c.segment((x, 0), (x, y), color="muted", width=style.CTRL, dash="dotted")
        c.point((x, y), r=1.8)
        c.label((x, 0), name, pos="below", size="footnotesize")
    c.brace((P9, -0.16), (P1, -0.16), r"W(0.1)", size="footnotesize")
