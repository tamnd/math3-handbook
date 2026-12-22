"""G13, Chapter 1, fig:lrs-local. Two morphisms of ringed spaces from the point with the field K to the space {s, eta}.

The program takes R = Z localized at 3 and K = Q. It checks that 3 is not a unit of R and is a unit of K, so the inclusion is
not local, and that the open sets of the space are the empty set, {eta} and the whole space.
"""

from fractions import Fraction as F

from mhb.figlib import FULL, figure, tint

in_R = lambda a: a.denominator % 3 != 0
assert in_R(F(3)) and not in_R(1 / F(3))
U = {"s": {"s", "eta"}, "eta": {"eta"}}
opens = [W for W in (set(), {"s"}, {"eta"}, {"s", "eta"}) if all(U[x] <= W for x in W)]
assert opens == [set(), {"eta"}, {"s", "eta"}]

ALT = ("Two panels. In each one a point with the ring K is above a box with two points: s with the ring R, and the open point eta "
       "with the ring K, which has a circle around it. Left: an arrow goes from the point down to eta, with the identity of K. "
       "Right: an arrow goes down to s, with the inclusion of R in K, and pi becomes a unit.")

S, E, H = (0.0, 0.0), (1.9, 0.0), 1.55


@figure("g13-lrs-local", size=(FULL, 2.5), panels=2, alt=ALT)
def local(*cs):
    for k, c in enumerate(cs):
        c.rounded_rect(-0.65, -0.75, 2.6, 0.42, 0.25, color="muted", width=0.7)
        c.circle((E[0], -0.16), 0.44, color="accent", width=0.8, fill=tint("accent", 0.85))
        c.point(S, "s", pos="left", color="ink", r=2.0)
        c.point(E, r"\eta", pos="left", color="ink", r=2.0, hollow=True)
        c.label((S[0], -0.12), "R", pos="below")
        c.label((E[0], -0.12), "K", pos="below")
        x = E[0] if k == 0 else S[0]
        c.point((x, H), r"\ast", pos="left", color="ink", r=2.0)
        c.label((x, H + 0.05), "K", pos="above")
        c.arrow((x, H - 0.13), (x, 0.13), color="accent", width=1.1)
        if k == 0:
            c.label((x, 0.95), r"K \xrightarrow{\ \mathrm{id}\ } K", pos="left", size="footnotesize", gap=5)
        else:
            c.label((x, 1.12), r"R \subseteq K", pos="right", size="footnotesize", gap=5)
            c.label((x, 0.74), r"\pi \in \mathfrak{m}_R,\ \ \pi \in K^\times", pos="right", size="footnotesize", gap=5)
