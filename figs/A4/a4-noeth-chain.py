"""A4, Chapter 11, fig:noeth-chain. An ascending chain of ideals of Z that stops, beside one in Z[x_1, x_2, ...]
that does not.

Left: the chain (12), (12, 18), (12, 18, 15), (12, 18, 15, 10) of Z. The program computes each ideal as the gcd of
its generators, 12, 6, 3 and 1, and marks the multiples of the gcd among the integers 0 to 12 on each row. Right: the
chain (x_1) in (x_1, x_2) in (x_1, x_2, x_3) in ..., drawn as a column of ideals with a strict step between each two.
"""

from math import gcd

from mhb.figlib import FULL, figure

NEW = [12, 18, 15, 10]
D = []
g = 0
for n in NEW:
    g = gcd(g, n)
    D.append(g)
assert D == [12, 6, 3, 1]
assert all(D[k] % D[k + 1] == 0 and D[k] != D[k + 1] for k in range(3))   # each step is strict
N = 12

ALT = ("Two panels. Left: four rows of the integers 0 to 12, from bottom to top the ideals (12), (6), (3) and (1); "
       "each row marks the multiples of its generator, and the label on the right says which generator the step "
       "adds: 18, then 15, then 10. The top row marks every integer, and the chain stops. Right: a column of the "
       "ideals (x_1), (x_1, x_2), (x_1, x_2, x_3), (x_1, ..., x_4) joined by upward arrows marked as strict, with "
       "dots above to show that it never stops.")


def left_panel(c):
    for k, d in enumerate(D):
        y = 1.1 * k
        c.number_line(0, N, 1, y=y, labels=False, arrows="", over=0.2)
        for x in range(N + 1):
            if x % d == 0:
                c.point((x, y), color="accent", r=1.9)
        c.label((-0.6, y), f"({d})", pos="left", size="footnotesize")
        if k:
            c.label((N + 0.6, y), f"+\\,{NEW[k]}", pos="right", size="scriptsize", color="muted")
    for x in (0, 6, 12):
        c.label((x, 0), str(x), pos="below", size="scriptsize", gap=3)
    c.label((N / 2, 1.1 * 3 + 0.6), r"\text{in } \mathbb{Z} \text{, the chain stops}", pos="above", size="footnotesize")


def right_panel(c):
    names = ["(x_1)", "(x_1, x_2)", "(x_1, x_2, x_3)", "(x_1, \\dots, x_4)"]
    for k, s in enumerate(names):
        c.label((0, 1.1 * k), s, pos="center", size="footnotesize")
        c.arrow((0, 1.1 * k + 0.25), (0, 1.1 * (k + 1) - 0.25), color="accent", width=0.7)
        c.label((0, 1.1 * k + 0.55), "\\subsetneq", pos="right", size="scriptsize", color="accent", gap=5)
    c.label((0, 1.1 * 4), "\\vdots", pos="center", size="footnotesize")
    c.label((0, 1.1 * 4 + 0.4), r"\text{in } \mathbb{Z}[x_1, x_2, \dots] \text{, it never stops}", pos="above",
            size="footnotesize")


@figure("a4-noeth-chain", size=(FULL, 2.4), panels=2, share=False, aspect="auto", ratios=(1.5, 1), alt=ALT)
def chain(a, b):
    left_panel(a)
    right_panel(b)
