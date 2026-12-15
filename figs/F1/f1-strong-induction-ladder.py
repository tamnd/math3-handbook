"""F1, Chapter 7, fig:strong-induction-ladder. The step of ordinary induction and the step of strong induction.

The dots are the statements P(0), ..., P(6). (a) Ordinary induction: each step uses the one statement before it, so
the arrows go from k to k + 1. (b) Strong induction: the step to P(6) may use all of P(0), ..., P(5), so an arrow goes
from each earlier dot to 6. The method: the program lists the arrows of each kind of step and checks that the step of
(b) to 6 uses exactly the dots 0 to 5.
"""

from mhb.figlib import FULL, figure

N = 6
ORDINARY = [(k, k + 1) for k in range(N)]
STRONG = [(j, N) for j in range(N)]
assert sorted(j for j, _ in STRONG) == list(range(N)) and all(t == N for _, t in STRONG)

ALT = ("Two rows of seven dots numbered 0 to 6. In the first row an arrow goes from each dot to the next one. In the "
       "second row curved arrows go from each of the dots 0 to 5 to the dot 6, which is marked.")


def row(c):
    for k in range(N + 1):
        c.point((k, 0), color="accent" if k == N else "ink", r=2.2)
        c.label((k, 0), str(k), pos="below", size="footnotesize", gap=4)


@figure("f1-strong-induction-ladder", size=(FULL, 1.25), panels=2, alt=ALT)
def ladder(a, b):
    row(a)
    for j, k in ORDINARY:
        a.arrow((j + 0.12, 0), (k - 0.12, 0), color="accent" if k == N else "ink")
    a.caption = r"$P(k)$ gives $P(k + 1)$"
    row(b)
    for j, k in STRONG:
        span = k - j
        b.path([(j + 0.08 + (k - j - 0.16) * t, 0.13 * span * 4 * t * (1 - t) + 0.08) for t in
                [i / 30 for i in range(31)]], color="accent", width=0.8, arrow="->")
    b.caption = r"$P(0), \dots, P(5)$ give $P(6)$"
