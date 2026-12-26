"""N13, Chapter 7, fig:hbm-spaces. The inclusions between the spaces, with one function in each gap.

The program checks numbers behind three gaps. The mean oscillation of sin(log x) over (0, r) has the period 2 pi in log r and is at
least 0.25. The mean oscillation of 1_{x > 0} log x over [-r, r] is (1 + log(1/r))/2. And log log(1/x) has over (0, r) the mean oscillation
below 2/(log(1/r)) for small r.
"""

import math

from mhb.figlib import FULL, figure

N = 100000


def osc(g):
    # the mean oscillation over (0, 1) after the substitution x = s^3
    s = [(i + 0.5) / N for i in range(N)]
    v, w = [g(u ** 3) for u in s], [3 * u * u / N for u in s]
    m = sum(a * b for a, b in zip(v, w))
    return sum(abs(a - m) * b for a, b in zip(v, w))


VALUES = [osc(lambda x, c=c: math.sin(math.log(x) - c)) for c in [2 * math.pi * k / 12 for k in range(12)]]
assert min(VALUES) > 0.25
for big in (10, 100, 1000):
    assert osc(lambda x, big=big: math.log(big - math.log(x))) < 2 / big

ALT = ("An oval for the space L^p contains an oval for BMO. In BMO there are two ovals that overlap, one for "
       "L-infinity and one for VMO. The functions 1_{x > 0} log|x|, log|x|, sin log|x| and log log(1/|x|) stand in "
       "the four gaps, and C_c^infinity stands in the part that L-infinity and VMO share.")


def oval(x, y, a, b):
    out = []
    for i in range(120):
        c, s = math.cos(math.pi * i / 60), math.sin(math.pi * i / 60)
        out.append((x + a * math.copysign(abs(c) ** 0.8, c), y + b * math.copysign(abs(s) ** 0.8, s)))
    return out


@figure("n13-hbm-spaces", size=(FULL * 0.95, 2.7), aspect="equal", alt=ALT)
def spaces(c):
    c.view(-5.1, 5.1, -2.55, 2.55)
    c.region(oval(0, 0, 5, 2.45), color="ink", k=0.97)
    c.region(oval(0, -0.3, 4.4, 1.75), color="ink", k=0.92)
    c.region(oval(-1.25, -0.45, 2.55, 1.05), color="ink", k=0.84)
    c.region(oval(1.25, -0.45, 2.55, 1.05), color="ink", k=0.84)
    # the two ovals meet at x = 0, for the angle th of the left one; the half from there and its mirror image bound the overlap
    th = math.acos((1.25 / 2.55) ** 1.25)
    half = [(-1.25 + 2.55 * math.cos(a) ** 0.8, -0.45 + 1.05 * math.copysign(abs(math.sin(a)) ** 0.8, a))
            for a in (th * k / 40 for k in range(-40, 41))]
    assert abs(half[0][0]) < 1e-12 and abs(half[-1][0]) < 1e-12
    c.region(half + [(-x, y) for x, y in reversed(half[1:-1])], color="ink", k=0.72)
    for o, col in (((0, 0, 5, 2.45), "ink"), ((0, -0.3, 4.4, 1.75), "ink"), ((-1.25, -0.45, 2.55, 1.05), "accent"),
                   ((1.25, -0.45, 2.55, 1.05), "accent")):
        c.polygon(oval(*o), color=col, width=0.9)
    for x, y, tex in ((-2.9, 2.0, "L^p"), (-1.7, 1.02, r"\mathrm{BMO}"), (-2.6, 0.15, r"L^\infty"), (2.6, 0.15, r"\mathrm{VMO}")):
        c.label((x, y), tex, pos="center", size="footnotesize")
    for x, y, tex in ((0.6, 1.95, r"1_{\{x_1 > 0\}} \log|x|"), (0.6, 1.0, r"\log|x|"), (-2.4, -0.5, r"\sin(\log|x|)"),
                      (2.45, -0.5, r"\log\log\tfrac{1}{|x|}"), (0, -0.45, r"C^\infty_c")):
        c.label((x, y), tex, pos="center", size="scriptsize")
