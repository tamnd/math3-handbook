"""P4, Chapter 1, fig:kext-projection. The map pi_JI for J = {t_1, t_2, t_3} and I = {t_1, t_3}.

No random numbers. Panel (a) draws a smooth path w on [0, 4] and its values at t_1 = 0.8, t_2 = 2 and t_3 = 3.3; the
values at t_1 and t_3, which pi_JI keeps, are filled, and the value at t_2 is hollow. Panel (b) draws the triangle
of the maps pi_J from E^T to E^J, pi_I from E^T to E^I and pi_JI from E^J to E^I. The program checks on the path that
pi_I = pi_JI o pi_J, with the maps written as restrictions of dictionaries.
"""

import math

from mhb.figlib import FULL, figure


def omega(t):
    return 1.2 + 0.6 * math.sin(1.7 * t) + 0.25 * t


TIMES = {"t_1": 0.8, "t_2": 2.0, "t_3": 3.3}
J, I = ["t_1", "t_2", "t_3"], ["t_1", "t_3"]


def restrict(f, keys):
    return {k: f[k] for k in keys}


path = {k: omega(v) for k, v in TIMES.items()}
assert restrict(restrict(path, J), I) == restrict(path, I)

ALT = ("Two panels. (a) A smooth wavy path with three marked times; dots on the path at the first and the third "
       "time are filled, and the dot at the middle time is hollow. (b) A triangle of three spaces joined by "
       "arrows: from the space of all paths to the values at three times, to the values at two times, and "
       "directly from the paths to the two times.")


@figure("p4-kext-projection", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def projection(a, b):
    a.axes(0, 4.1, 0, 3.0, xlabel="t", ylabel="", xticks=(), yticks=(), over=0.15, zero="")
    a.function(omega, 0, 4, color="ink", width=0.9)
    a.label((3.9, omega(3.9)), r"\omega", pos="above", size="footnotesize")
    for k, t in TIMES.items():
        keep = k in I
        a.helper((t, 0), (t, omega(t)))
        a.point((t, omega(t)), color="accent" if keep else "ink", hollow=not keep, r=1.8)
        a.label((t, 0), k, pos="below", size="footnotesize")
    a.caption = r"$\omega$ at $J$; $\pi_{JI}$ keeps $t_1, t_3$"
    b.view(-0.6, 6.6, -0.9, 3.4)
    P = {"T": (0.5, 2.6), "J": (5.5, 2.6), "I": (5.5, 0.0)}
    b.label(P["T"], r"E^T", pos="center", size="footnotesize")
    b.label(P["J"], r"E^J", pos="center", size="footnotesize")
    b.label(P["I"], r"E^I", pos="center", size="footnotesize")
    b.arrow((1.2, 2.6), (4.8, 2.6), width=0.6, label=r"\pi_J", at=0.5, pos="above")
    b.arrow((5.5, 2.15), (5.5, 0.45), color="accent", width=0.9, label=r"\pi_{JI}", at=0.5, pos="right")
    b.arrow((1.0, 2.25), (4.9, 0.25), width=0.6, label=r"\pi_I", at=0.5, pos="below left")
    b.caption = r"$\pi_I = \pi_{JI} \circ \pi_J$"
