"""N11, Chapter 5, fig:emx-truncation. The set where u > k, and the square of the gradient of (u - k)_+.

u is a smooth step up, a flat top with the height 1, and a smooth step down on (0, 3), with the level k = 0.6. The
program checks that the gradient of the truncation is 0 below the level and on the flat top.
"""

from mhb.figlib import FULL, figure

K = 0.6


def step(t):
    t = min(max(t, 0.0), 1.0)
    return 3 * t * t - 2 * t ** 3


def u(x):
    return step((x - 0.1) / 1.1) if x < 1.5 else 1 - step((x - 1.8) / 1.0)


def dv2(x):
    if u(x) <= K:
        return 0.0
    return ((u(x + 1e-6) - u(x - 1e-6)) / 2e-6) ** 2


XS = [3 * i / 600 for i in range(601)]
ABOVE = [x for x in XS if u(x) > K]
A, B = ABOVE[0], ABOVE[-1]
assert dv2(1.5) == 0 and dv2(0.3) == 0 and dv2(A + 0.05) > 1 and dv2(B - 0.05) > 1
assert abs(A - 0.725) < 0.01 and abs(B - 2.235) < 0.01

ALT = ("(a) A graph that rises from 0 to a flat top at 1 and falls again. A dashed horizontal line marks the level k. "
       "The part of the region under the graph that lies above the level is shaded. (b) The square of the gradient of "
       "the truncated function: two bumps that start or end with a jump at the points where the graph crosses the "
       "level, and 0 between them where the top is flat.")


@figure("n11-emx-truncation", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(one, two):
    one.polygon([(A, K)] + [(x, u(x)) for x in ABOVE] + [(B, K)], fill="light!55", color="light!55", width=0.2,
                layer=0)
    one.axes(0, 3, 0, 1.2, xlabel="x", ylabel="u", xticks=[A, B], xticklabels=["", ""], yticks=[K, 1],
             yticklabels=["k", "1"], over=0.12)
    one.segment((0, K), (3, K), color="muted", width=0.9, dash="dashed")
    one.path([(x, u(x)) for x in XS], color="accent", width=1.5)
    for x in (A, B):
        one.segment((x, 0), (x, K), color="muted", width=0.5, dash="dotted")
    one.label((1.48, 0), r"\{ u > k \}", pos="above", size="footnotesize", gap=3)
    two.axes(0, 3, 0, 2.6, xlabel="x", ylabel=r"|\nabla v|^2", xticks=[A, B], xticklabels=["", ""], yticks=[1, 2],
             over=0.12)
    two.path([(0, 0), (A, 0)], color="accent", width=1.5)
    two.path([(x, dv2(x)) for x in ABOVE[1:-1]], color="accent", width=1.5)
    two.path([(B, 0), (3, 0)], color="accent", width=1.5)
    for x in (A, B):
        side = 0.01 if x == A else -0.01
        two.segment((x, 0), (x, dv2(x + side)), color="muted", width=0.5, dash="dotted")
