"""C6, Chapter 1, fig:ltis-worst-input. The bounded input that makes a filter answer as strongly as possible.

The response is h[n] = 0.8^n cos(pi n / 3) for n >= 0, and the input at the time k <= 0 is the sign of h[-k]. The
program checks that the output at the time 0 is ||h||_1 = 1.72/0.488 = 3.5246, and that no output value is larger.
The signs of h change after every three samples, so the output also reaches -||h||_1 and ||h||_1 in turn at the times
-3, -6 and so on. After the time 0 the input is 0."""

import math

from mhb.figlib import FULL, figure

from _ltis import Ax

M = 200


def h(n):
    return 0.8**n * math.cos(math.pi * n / 3) if n >= 0 else 0.0


def x(k):
    return 0 if k > 0 else 1 if h(-k) > 0 else -1


def y(n):
    return sum(h(j) * x(n - j) for j in range(M))


NORM = 1.72 / 0.488
assert abs(sum(abs(h(n)) for n in range(M)) - NORM) < 1e-12 and abs(NORM - 3.525) < 5e-4
assert abs(y(0) - NORM) < 1e-12
assert all(abs(y(n)) < NORM + 1e-12 for n in range(-60, 30)) and abs(y(-3) + NORM) < 1e-12

ALT = ("Three plots with samples as dots on stems. The response starts at 1 and swings around 0 with a period of six "
       "samples and falling size. The input before the time 0 has only the values 1 and -1, three of each in turn. "
       "The output swings between -3.525 and 3.525, reaches the dotted line at 3.525 at the time 0, and dies out after it.")


@figure("c6-ltis-worst-input", size=(FULL, 1.75), panels=3, aspect="auto", share=False, alt=ALT)
def worst(cs):
    w, ht = 1.35, 1.15
    a, b, c = cs
    for k in cs:
        k.view(-0.2, 1.68, -0.17, 1.4)
    ax = Ax(a, (-0.5, 15), (-1.2, 1.2), w, ht, xticks=[(5, "5"), (10, "10")], yticks=[(-1, "-1"), (1, "1")], xlabel="n")
    ax.stems([(n, h(n)) for n in range(15)], color="accent", r=1.2)
    a.caption = "$h[n]$"
    ax = Ax(b, (-15, 3), (-1.2, 1.2), w, ht, xticks=[(-10, ""), (-5, "")], yticks=[(-1, ""), (1, "")], xlabel="k")
    for t in (-10, -5):
        b.label(ax(t, -1.2), str(t), pos="center", size="scriptsize")
    ax.stems([(k, x(k)) for k in range(-15, 1)], r=1.2)
    b.caption = "the input $x[k]$"
    ax = Ax(c, (-15, 8), (-4, 4), w, ht, xticks=[(-10, ""), (5, "")], yticks=[(3.525, "")], xlabel="n")
    for t in (-10, 5):
        c.label(ax(t, -4.7), str(t), pos="center", size="scriptsize")
    c.segment(ax(-15, NORM), ax(8, NORM), color="muted", width=0.5, dash="dotted")
    ax.stems([(n, y(n)) for n in range(-15, 8) if n], r=1.2)
    ax.stems([(0, y(0))], color="accent", r=2)
    c.label(ax(0.4, NORM), "3.525", pos="above right", size="scriptsize", color="accent")
    c.caption = "the output"
