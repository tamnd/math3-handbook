"""N6, Chapter 9, fig:radn-singular. Three mutually singular measures on [0, 1].

The distribution functions x -> lambda([0, x]) of Lebesgue measure m, of the point mass at 1/2 and of the Cantor
measure, with a mark under each graph for a set that carries the measure: [0, 1] for m (which also lives on [0, 1] minus
C and 1/2, a set of full measure), the point 1/2, and the Cantor set C (drawn at level 4 of its construction, 16
intervals).

The program computes the Cantor function from ternary digits, checks c(1/4) = 1/3 and c(1/3) = 1/2, checks that
1/2 is not in C, and checks that the 16 intervals of the level 4 have total length (2/3)^4.
"""

from mhb.figlib import FULL, figure


def cantor(x, digits=40):
    if x <= 0:
        return 0.0
    if x >= 1:
        return 1.0
    c, b = 0.0, 0.5
    for _ in range(digits):
        x *= 3
        d = int(x)
        x -= d
        if d == 1:
            return c + b
        c += b * (d == 2)
        b /= 2
    return c


def level(k):
    iv = [(0.0, 1.0)]
    for _ in range(k):
        iv = [p for lo, hi in iv for p in ((lo, lo + (hi - lo) / 3), (hi - (hi - lo) / 3, hi))]
    return iv


C4 = level(4)
assert abs(cantor(0.25) - 1 / 3) < 1e-9 and abs(cantor(1 / 3) - 0.5) < 1e-9
assert abs(sum(hi - lo for lo, hi in C4) - (2 / 3) ** 4) < 1e-12 and len(C4) == 16
assert not any(lo <= 0.5 <= hi for lo, hi in level(1))

ALT = ("Three small graphs on [0, 1]. Left: the diagonal line y = x, with a thick line under all of [0, 1]. Middle: "
       "a step from 0 to 1 at x = 1/2, with a dot under x = 1/2. Right: the Cantor staircase, with sixteen short "
       "thick pieces under it that mark the Cantor set.")

YB = -0.32


@figure("n6-radn-singular", size=(FULL, 1.8), panels=3, share=False, aspect="auto", alt=ALT)
def singular(p, q, r):
    for c in (p, q, r):
        c.axes(0, 1.08, YB - 0.06, 1.12, xlabel="x", ylabel="", xticks=[0.5, 1], xticklabels=["1/2", "1"],
               yticks=[1], over=0.06)
    p.function(lambda x: x, 0, 1, n=2, color="accent", width=1.2)
    p.segment((0, YB), (1, YB), color="accent", width=2.0)
    p.caption = r"$m$"
    q.segment((0, 0), (0.5, 0), color="accent", width=1.2)
    q.segment((0.5, 1), (1, 1), color="accent", width=1.2)
    q.point((0.5, 0), hollow=True, r=1.4, color="accent")
    q.point((0.5, 1), r=1.4, color="accent")
    q.point((0.5, YB), r=1.8, color="accent")
    q.caption = r"$\delta_{1/2}$"
    xs = [i / 1458 for i in range(1459)]
    r.curve([(x, cantor(x)) for x in xs], color="accent", width=1.2)
    for lo, hi in C4:
        r.segment((lo, YB), (hi, YB), color="accent", width=2.0)
    r.caption = r"$\mu_c$"
