"""A6, Chapter 10, fig:ssm-simple. The submodules of a simple module S and of Z/4.

Left: S over 0, one step. Right: Z/4 over 2Z/4 over 0. The program builds the subgroups of Z/4 and checks that
they form a chain of three, with each step of index 2, so each step is simple.
"""

from mhb.figlib import FULL, figure

SUBS = sorted({frozenset((k * d) % 4 for k in range(4)) for d in range(4)}, key=len, reverse=True)
assert [len(s) for s in SUBS] == [4, 2, 1]
assert all(a > b for a, b in zip(SUBS, SUBS[1:]))
assert [len(a) // len(b) for a, b in zip(SUBS, SUBS[1:])] == [2, 2]

ALT = ("Two diagrams of submodules. On the left, a simple module S at the top and 0 at the bottom, joined by one "
       "line. On the right, Z mod 4 at the top, 2 Z mod 4 in the middle and 0 at the bottom, joined by two lines, "
       "each labelled Z mod 2. The lines are in the accent colour.")


def chain(c, x, names, step):
    for i, (a, b) in enumerate(zip(names, names[1:])):
        c.path([(x, -i * step - 0.17), (x, -(i + 1) * step + 0.17)], color="accent", width=1.0)
        c.label((x, -(i + 0.5) * step), r"\mathbb{Z}/2" if len(names) > 2 else "", pos="right",
                size="footnotesize", color="accent")
    for i, n in enumerate(names):
        c.label((x, -i * step), n, pos="center", size="footnotesize")


@figure("a6-ssm-simple", size=(FULL, 1.5), alt=ALT)
def simple(c):
    chain(c, 0.0, ["S", "0"], 1.6)
    chain(c, 1.4, [r"\mathbb{Z}/4", r"2\mathbb{Z}/4", "0"], 0.8)
