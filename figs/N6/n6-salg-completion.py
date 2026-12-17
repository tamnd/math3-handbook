"""N6, Chapter 2, fig:salg-completion. What the completion of a measure adds.

A measure space drawn as a rectangle Omega. The set A is measurable. The set Z is measurable with mu(Z) = 0, drawn as
a thin curve. A subset N of Z need not be measurable. The completion adds every set A u N with A measurable and N
inside a null set, and gives it the measure mu(A).

The program checks that the null curve crosses the set A, so that A u N differs from A on both sides.
"""

import math

from mhb.figlib import FULL, figure


def blob(t):
    r = 1.0 + 0.18 * math.cos(3 * t) + 0.08 * math.sin(2 * t)
    return 1.9 + 1.25 * r * math.cos(t), 1.3 + 0.85 * r * math.sin(t)


A = [blob(2 * math.pi * k / 120) for k in range(120)]
Z = [(0.5 + 0.04 * k, 0.4 + 0.9 * math.sin(0.05 * k) + 0.0025 * k * k / 10) for k in range(0, 101)]
N = Z[20:42] + Z[60:83]
assert min(x for x, _ in A) < 1.0 < max(x for x, _ in A)
ALT = ("A rectangle with a shaded blob A inside. A thin wavy curve Z runs across the rectangle and through the blob; "
       "a note says mu(Z) = 0. Two pieces of the curve are marked with dots as the set N, a part of Z that need not "
       "be measurable. A note says that A union N gets the measure mu(A).")


@figure("n6-salg-completion", size=(FULL * 0.7, 2.1), aspect="equal", alt=ALT)
def completion(c):
    c.polygon([(0, 0), (4.6, 0), (4.6, 2.8), (0, 2.8)], color="ink", width=0.6)
    c.label((0.05, 2.75), r"\Omega", pos="below right", size="small")
    c.region(A, color="accent", k=0.8, edge="accent", width=0.6)
    c.label((1.75, 0.8), "A", pos="center", size="small", color="accent")
    c.path(Z, color="ink", width=0.7)
    c.label((4.45, 2.5), r"Z, \ \mu(Z) = 0", pos="left", size="footnotesize")
    for i in range(0, len(N), 2):
        c.point(N[i], color="ink", r=1.3)
    c.label(N[8], r"N \subseteq Z", pos="below right", size="footnotesize")
    c.text((2.3, -0.32), r"$\bar\mu(A \cup N) = \mu(A)$", size="footnotesize")
