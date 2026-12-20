"""S20, Chapter 10, fig:inf-achilles (01-inf-zeno.md).

Places against time. Achilles runs at 10 m/s from 0, the tortoise moves at 1 m/s from 10 m. The ends of the stages are
at the times 1, 1.1, 1.11 s, where Achilles reaches the place the tortoise had at the start of the stage. The lines meet
at t = 10/9 s and the place 100/9 m. Time is drawn 5 units per second and place 0.25 units per metre.
"""
from fractions import Fraction as F

from mhb.figlib import FULL, figure

SX, SY = 5.0, 0.25
T = F(10, 9)
assert 10 * T == 10 + T
stages = [sum(F(1, 10 ** j) for j in range(n)) for n in range(1, 4)]
assert [float(s) for s in stages] == [1.0, 1.1, 1.11]
# at the end of stage n Achilles stands where the tortoise was at the end of stage n - 1
prev = [F(0)] + stages[:-1]
assert all(10 * s == 10 + p for s, p in zip(stages, prev))


def P(t, x):
    return (float(t) * SX, float(x) * SY)


@figure("s20-inf-achilles", size=(FULL * 0.8, 2.2), aspect="auto", alt="A graph of place in metres against time in seconds. A steep line for Achilles starts at 0. A flat line for the tortoise starts at 10 metres. Dots on the steep line at the times 1, 1.1 and 1.11 seconds crowd towards the point where the lines meet, at ten ninths of a second and about 11.1 metres.")
def achilles(c):
    tmax = 1.4
    c.axes(0, tmax * SX, 0, 14 * SY, xlabel=r"t \text{ (s)}", ylabel=r"\text{place (m)}",
           xticks=[0.5 * SX, 1 * SX], xticklabels=["0.5", "1"], yticks=[5 * SY, 10 * SY], yticklabels=["5", "10"])
    c.segment(P(0, 0), P(F(14, 10), 14), color="accent", width=1.2)
    c.segment(P(0, 10), P(tmax, 10 + F(14, 10)), color="ink", width=1.0)
    c.text(P(F(4, 10), 4), "Achilles", pos="below right", size="footnotesize", color="accent")
    c.text(P(F(2, 10), F(102, 10)), "tortoise", pos="above", size="footnotesize")
    for s in stages:
        c.point(P(s, 10 * s), color="accent", r=1.8)
        c.segment(P(s, 0), P(s, 10 * s), color="muted", dash="dotted")
    c.point(P(T, 10 * T), color="ink", r=2.2, hollow=True)
    c.label(P(T, 10 * T), r"\left(\tfrac{10}{9}, \tfrac{100}{9}\right)", pos="above left", size="footnotesize")
