"""T3, Chapter 8, fig:ansg-l-one. The values L(1, chi_D) for all fundamental discriminants with 1 < |D| <= 1000.

The program checks the least value on each side, 0.2461 at D = -163 and 0.2911 at D = 437."""
from _ansg import l_one
from _anzr import fundamental
from mhb.figlib import FULL, figure

L = {D: l_one(D) for D in range(-1000, 1001) if D != 1 and fundamental(D)}
assert sum(D < 0 for D in L) == 305 and sum(D > 0 for D in L) == 302
left, right = min((L[D], D) for D in L if D < 0), min((L[D], D) for D in L if D > 0)
assert left[1] == -163 and abs(left[0] - 0.246069) < 1e-6 and right[1] == 437 and abs(right[0] - 0.291061) < 1e-6
assert max(L.values()) < 3.7
ALT = ("Two clouds of points, for negative D at the left and positive D at the right of a dotted line. Most values lie "
       "between 0.3 and 3, and the highest is near 3.65 at the left end. The two lowest points have circles, one at D = -163 with "
       "the height 0.25 and one at D = 437 with the height 0.29.")


@figure("t3-ansg-l-one", size=(FULL * 0.95, 2.8), aspect="auto", alt=ALT)
def l_values(c):
    c.axes(-10, 10, 0, 4, xlabel="D", ylabel=r"L(1, \chi_D)", xticks=[-10, -5, 0, 5, 10], origin=(-10, 0), over=0.4, zero="",
           xticklabels=["-1000", "-500", "0", "500", "1000"], yticks=[1, 2, 3, 4])
    c.segment((0, 0), (0, 4), color="muted", dash="dotted", width=0.8)
    c.points([(D / 100, y) for D, y in L.items()], color="accent", r=1.0)
    for y, D in (left, right):
        c.point((D / 100, y), color="ink", hollow=True, r=2.6)
        c.point((D / 100, y), color="accent", r=1.0)
        c.label((D / 100, y), str(D), pos="left", size="scriptsize", gap=4, halo=True)
