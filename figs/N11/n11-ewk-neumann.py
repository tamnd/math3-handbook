"""N11, Chapter 3, fig:ewk-neumann. The Neumann problem -u'' = x - 1/2 on (0, 1).

The solutions are x^2/4 - x^3/6 + t. The program checks the equation, the two boundary conditions and the mean 1/24
of the function with t = 0.
"""

from mhb.figlib import FULL, figure


def u(x):
    return x * x / 4 - x ** 3 / 6


def du(x):
    return x / 2 - x * x / 2


assert du(0) == 0 and du(1) == 0
for x in (0.2, 0.5, 0.9):
    assert abs(-(du(x + 1e-5) - du(x - 1e-5)) / 2e-5 - (x - 0.5)) < 1e-6
MEAN = sum(u((i + 0.5) / 1000) for i in range(1000)) / 1000
assert abs(MEAN - 1 / 24) < 1e-6

ALT = ("Two panels over x from 0 to 1. (a) A rising line from -0.5 to 0.5 with two equal shaded triangles, one below"
       " the axis on the left and one above it on the right. (b) Five parallel rising curves that are flat at both "
       "ends. The middle one is strong and crosses the axis at x = 0.5.")
XS = [i / 100 for i in range(101)]


@figure("n11-ewk-neumann", size=(FULL * 0.9, 1.8), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.polygon([(0, 0), (0.5, 0), (0, -0.5)], fill="accent!15", color="accent!15", width=0.2, layer=1)
    one.polygon([(1, 0), (0.5, 0), (1, 0.5)], fill="accent!15", color="accent!15", width=0.2, layer=1)
    one.axes(0, 1, -0.55, 0.55, xlabel="x", ylabel="f", xticks=[1], yticks=[-0.5, 0.5],
             yticklabels=[r"-\tfrac12", r"\tfrac12"], over=0.1)
    one.path([(0, -0.5), (1, 0.5)], color="accent", width=1.4)
    one.label((0.15, -0.14), "-", pos="center", size="footnotesize")
    one.label((0.85, 0.14), "+", pos="center", size="footnotesize")
    two.axes(0, 1.06, -0.11, 0.11, xlabel="x", ylabel="u", xticks=[1], yticks=[-0.1, 0, 0.1], origin=(0, -0.11),
             over=0.1 * 0.22)
    two.segment((0, 0), (1, 0), color="muted", width=0.5, dash="dotted")
    for k in (-2, -1, 1, 2):
        two.path([(x, u(x) - 1 / 24 + 0.03 * k) for x in XS], color="muted", width=0.8)
    two.path([(x, u(x) - 1 / 24) for x in XS], color="accent", width=1.5)
