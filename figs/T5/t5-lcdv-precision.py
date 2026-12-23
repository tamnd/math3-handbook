"""T5, Chapter 4, fig:lcdv-precision. The extra digits g with p^g <= T for T terms of the logarithm, p = 2 and p = 5.

The program computes g as the largest order of a denominator up to T.
"""

from mhb.figlib import FULL, figure

TOP = 135


def order(n, p):
    v = 0
    while n % p == 0:
        n, v = n // p, v + 1
    return v


def guard(p):
    out, g = [], 0
    for n in range(1, TOP + 1):
        g = max(g, order(n, p))
        assert p ** g <= n < p ** (g + 1)
        out.append(g)
    return out


G = {p: guard(p) for p in (2, 5)}
STEPS = {p: [i + 1 for i in range(1, TOP) if G[p][i] > G[p][i - 1]] for p in G}
assert STEPS == {2: [2, 4, 8, 16, 32, 64, 128], 5: [5, 25, 125]} and G[2][99] == 6 and G[5][99] == 2

ALT = ("Two step functions of the number T of terms up to 135. For p = 2 the steps are at 2, 4, 8, 16, 32, 64 and 128, and "
       "the last value is 7. For p = 5 the steps are at 5, 25 and 125, and the last value is 3.")


@figure("t5-lcdv-precision", size=(FULL * 0.85, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.view(-10, 152, -1.2, 8.1)
    for v in range(8):
        c.segment((0, v), (TOP, v), color="light", width=0.5)
        c.label((-1.5, v), str(v), pos="left", size="scriptsize", color="muted")
    c.segment((0, 0), (0, 7.6), color="ink", width=0.6)
    c.segment((0, 0), (TOP + 3, 0), color="ink", width=0.6)
    for t in (25, 50, 75, 100, 125):
        c.segment((t, 0), (t, 0.12), color="ink", width=0.6)
        c.label((t, -0.05), str(t), pos="below", size="scriptsize", color="muted")
    for p, color in ((2, "accent"), (5, "ink")):
        cuts = [1] + STEPS[p] + [TOP]
        for g, (a, b) in enumerate(zip(cuts, cuts[1:])):
            c.segment((a, g), (b, g), color=color, width=1.7)
            if g:
                c.segment((a, g - 1), (a, g), color=color, width=0.6, dash="dotted")
        c.label((TOP + 1.5, G[p][-1]), f"p = {p}", pos="right", size="footnotesize", color=color)
    c.label((TOP + 4, 0), "T", pos="right", size="footnotesize")
    c.label((1.5, 7.7), "g", pos="right", size="footnotesize")
