"""P3, Chapter 4, fig:slaw-truncation. The three series of one term: a heavy tailed density cut at the level c = 2.

The density is the Student law with nu = 1.5 degrees of freedom. The tails beyond +-2 are shaded; their mass is
P(|X| > 2). The truncation Y = X 1{|X| <= 2} has the mean 0 (a dot) and the standard deviation sd(Y), drawn as a
bar from -sd(Y) to sd(Y). The masses are computed with the midpoint rule on [0, 2] and on a log grid of [2, 10^6],
plus the exact tail beyond 10^6 for the power law. The program checks that the total mass is 1 to 10^-4.
"""

import math

from mhb.figlib import FULL, figure

NU, C = 1.5, 2.0
K = math.gamma((NU + 1) / 2) / (math.sqrt(NU * math.pi) * math.gamma(NU / 2))


def f(x):
    return K * (1 + x * x / NU) ** (-(NU + 1) / 2)


def integrate(g, a, b, n=4000):
    h = (b - a) / n
    return sum(g(a + (i + 0.5) * h) for i in range(n)) * h


INNER = 2 * integrate(f, 0, C)
VARY = 2 * integrate(lambda x: x * x * f(x), 0, C)
LOGS = [math.log(C) + i * (math.log(1e6) - math.log(C)) / 20000 for i in range(20001)]
TAIL = sum(f(math.exp((u + v) / 2)) * (math.exp(v) - math.exp(u)) for u, v in zip(LOGS, LOGS[1:]))
TAIL += K * NU ** ((NU + 1) / 2) * 1e6 ** (-NU) / NU
PTAIL = 2 * TAIL
assert abs(INNER + PTAIL - 1) < 1e-4
SD = math.sqrt(VARY)

ALT = (f"A peaked bell-shaped density over -6 to 6 with heavy tails. The two tails beyond -2 and 2 are shaded, with "
       f"mass {PTAIL:.3f}. A dot at 0 marks the mean of the truncation, and a bar from {-SD:.2f} to {SD:.2f} its "
       "standard deviation.")


@figure("p3-slaw-truncation", size=(FULL * 0.8, 2.0), aspect="auto", alt=ALT)
def truncation(c):
    c.axes(-6, 6, 0, 0.42, xlabel="x", ylabel="", xticks=[-C, C], yticks=[0.1, 0.2, 0.3],
           xticklabels=["-c", "c"], origin=(-6, 0), over=0.02)
    for s in (-1, 1):
        xs = [s * (C + i * 4 / 80) for i in range(81)]
        c.region([(s * C, 0)] + [(x, f(x)) for x in xs] + [(s * 6, 0)], color="series2")
    c.function(f, -6, 6, color="ink", width=0.8)
    c.segment((-SD, 0.05), (SD, 0.05), color="series1", width=1.2)
    c.point((0, 0.05), color="series1")
    c.label((SD, 0.05), r"\pm\,\mathrm{sd}(Y)", pos="right", size="footnotesize", color="series1")
    c.label((4.2, f(4.2)), r"\mathbb{P}(\lvert X\rvert > c)", pos="above", size="footnotesize")
