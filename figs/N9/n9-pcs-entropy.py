"""N9, Chapter 10, fig:pcs-entropy. Characteristics of Burgers' equation at a jump with the speed 1/2.

The program asserts that the speed 1/2 is the mean of the two values, and that in (a) each point beside the jump has a
characteristic that comes from t = 0, while in (b) the characteristic comes from the jump at a time t > 0.
"""

from mhb.figlib import FULL, figure

TOP, S = 2.4, 0.5
assert S == (1 + 0) / 2


def birth(x, t, u):
    """The earliest time to which the line with the speed u through (x, t) can be followed back beside the jump."""
    r = t
    while r > 0 and (x - u * (t - r) - S * r) * (x - S * t) > 0:
        r -= 0.001
    return max(r, 0.0)


assert birth(0.9, 2, 1) == 0 and birth(1.1, 2, 0) == 0
assert birth(0.9, 2, 0) > 1.5 and birth(1.1, 2, 1) > 1.5

ALT = ("Two panels with x across and t upward, each with a thick line of the same slope from the origin. (a) Sloped lines "
       "from the left and vertical lines from the right end at the thick line. (b) Vertical lines on the left and sloped "
       "lines on the right begin at the thick line and go away from it.")


@figure("n9-pcs-entropy", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def draw(a, b):
    for p in (a, b):
        p.axes(-1.8, 3.2, 0, TOP, xlabel="x", ylabel="t", xticks=[], yticks=[], over=0.15)
    for k in range(1, 21):                           # u = 1 on the left of the jump: x + s meets s/2
        x = -0.2 * k
        t0, t = max(0.0, -1.8 - x), min(TOP, -2 * x)
        if t0 < t:
            a.path([(x + t0, t0), (x + t, t)], color="muted", width=0.6, arrow="->")
    for k in range(1, 15):                           # u = 0 on the right: vertical lines
        x = 0.2 * k
        a.path([(x, 0), (x, min(TOP, 2 * x))], color="muted", width=0.6, arrow="->")
    for k in range(-8, 6):                           # (b) u = 0 on the left
        x = 0.2 * k
        b.path([(x, max(0.0, 2 * x)), (x, TOP)], color="muted", width=0.6, arrow="->")
    for k in range(-5, 14):                          # (b) u = 1 on the right
        x = 0.2 * k
        t0, t1 = max(0.0, -2 * x), min(TOP, 3.0 - x)
        if t0 < t1:
            b.path([(x + t0, t0), (x + t1, t1)], color="muted", width=0.6, arrow="->")
    for p, l, r in ((a, "u = 1", "u = 0"), (b, "u = 0", "u = 1")):
        p.segment((0, 0), (TOP / 2, TOP), color="series1", width=1.6)
        p.label((-0.75, 1.75), l, pos="center", size="footnotesize", halo=True)
        p.label((1.9, 1.35), r, pos="center", size="footnotesize", halo=True)
