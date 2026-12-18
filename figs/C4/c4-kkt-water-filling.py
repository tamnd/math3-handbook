"""C4, Chapter 3, fig:kkt-water-filling. Water-filling for the floors alpha = (1, 2, 4) and the total power 3.

The powers are p_i = max(nu - alpha_i, 0), and nu is the level where they sum to the total power. The program finds
nu by bisection, as alg:kkt-water-filling does, and checks nu = 3, p = (2, 1, 0) and the multiplier
lambda_3 = 1/nu - 1/alpha_3 = 1/12 of the inactive vessel."""

from mhb.figlib import WIDE, figure

ALPHA = (1.0, 2.0, 4.0)
P = 3.0


def total(nu):
    return sum(max(nu - a, 0.0) for a in ALPHA)


lo, hi = 0.0, max(ALPHA) + P
for _ in range(200):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if total(mid) < P else (lo, mid)
NU = (lo + hi) / 2
assert abs(NU - 3) < 1e-12
POW = [max(NU - a, 0.0) for a in ALPHA]
assert all(abs(p - q) < 1e-12 for p, q in zip(POW, (2, 1, 0)))
assert abs((1 / NU - 1 / ALPHA[2]) - 1 / 12) < 1e-12
GAP = 0.15

ALT = ("Three vessels side by side, each with a grey block at the bottom of height 1, 2 and 4, the floors. Tinted water "
       "fills the first two vessels up to a dashed horizontal line at the level 3, so the water is 2 deep over the "
       "first floor and 1 deep over the second. The third floor rises above the line and holds no water.")


@figure("c4-kkt-water-filling", size=(WIDE, 2.5), alt=ALT)
def water_filling(c):
    c.view(-0.9, 3.9, -0.7, 4.6)
    for i, a in enumerate(ALPHA):
        x0, x1 = i + GAP, i + 1 - GAP
        c.region([(x0, 0), (x1, 0), (x1, a), (x0, a)], color="muted", k=0.6, edge="ink")
        if POW[i] > 0:
            c.region([(x0, a), (x1, a), (x1, NU), (x0, NU)], color="accent", k=0.7)
            c.label(((x0 + x1) / 2, (a + NU) / 2), f"p_{i + 1} = {POW[i]:g}", size="footnotesize", pos="center")
        else:
            c.label(((x0 + x1) / 2, a), f"p_{i + 1} = 0", size="footnotesize", pos="above")
        c.label(((x0 + x1) / 2, 0), f"\\alpha_{i + 1} = {a:g}", size="footnotesize", pos="below")
    c.segment((-0.3, 0), (3.3, 0), color="ink")
    c.segment((-0.3, NU), (3.3, NU), color="accent", width=0.6, dash="dashed")
    c.label((-0.3, NU), "\\nu = 3", pos="left", size="footnotesize", color="accent")
