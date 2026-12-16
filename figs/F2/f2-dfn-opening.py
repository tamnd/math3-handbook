"""F2, Chapter 9, fig:dfn-opening. Four steps of the back-and-forth construction between A = Q and B = Q n (0, 1),
drawn as matched points on two lines, numbered in the order in which they are added.

Steps 1 and 3 take a point of A, steps 2 and 4 a point of B. The program checks that the four pairs keep the order,
so the matching lines do not cross.
"""

from mhb.figlib import FULL, figure

# (step, a in A, b in B, side of the chosen point)
STEPS = [(1, 0.0, 0.5, "A"), (2, -1.0, 0.25, "B"), (3, 2.0, 0.75, "A"), (4, 1.0, 0.6, "B")]
assert sorted(s[1] for s in STEPS) == [s[1] for s in sorted(STEPS, key=lambda s: s[2])]
assert all(0 < s[2] < 1 for s in STEPS)

ALT = ("Two horizontal lines, A equal to Q on top and B equal to Q between 0 and 1 below. Four pairs of points are "
       "joined by segments that do not cross, numbered 1 to 4. Pair 1 joins 0 in A to one half in B, pair 2 joins "
       "minus 1 to one quarter, pair 3 joins 2 to three quarters, pair 4 joins 1 to 0.6. In steps 1 and 3 the point "
       "in A is the chosen one, in steps 2 and 4 the point in B, and the chosen points are drawn in accent.")

H_IN = 1.35


def xa(a):
    return 3.0 + 2.2 * (a + 1)


def xb(b):
    return 1.2 + 11.0 * b


@figure("f2-dfn-opening", size=(FULL, H_IN), alt=ALT)
def opening(c):
    W, H = (FULL - 0.12) * 2.54, (H_IN - 0.12) * 2.54
    c.view(0, W, 0, H)
    ya, yb = H - 0.7, 0.6
    c.segment((1.0, ya), (W - 0.3, ya), color="light", width=0.4)
    c.segment((1.0, yb), (W - 0.3, yb), color="light", width=0.4)
    c.label((0.1, ya), r"A = \mathbb{Q}", pos="right", size="small", gap=0)
    c.label((0.1, yb + 0.45), r"B = \mathbb{Q} \cap (0, 1)", pos="right", size="small", gap=0)
    for k, a, b, side in STEPS:
        p, q = (xa(a), ya), (xb(b), yb)
        c.segment(p, q, color="muted", width=0.5)
        c.point(p, color="accent" if side == "A" else "ink")
        c.point(q, color="accent" if side == "B" else "ink")
        c.label((xa(a), ya), rf"{a:g}", pos="above", size="footnotesize")
        c.label((xb(b), yb), rf"{b:g}", pos="below", size="footnotesize")
        m = (0.5 * (p[0] + q[0]), 0.5 * (ya + yb))
        c.label(m, rf"{k}", pos="right", size="footnotesize", color="accent")
