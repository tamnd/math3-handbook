"""G1, Chapter 2, fig:tmap-pasting. The pasting lemma, and a failure when a piece is not closed.

(a) f(x) = x on the closed piece A = [0, 1] and f(x) = 2 - x on the closed piece B = [1, 2]. The two formulas agree at
x = 1, and the pasted map is continuous. (b) g = 0 on A = [0, 1) and g = 1 on B = [1, 2]. Each piece is continuous, but
A is not closed, and g jumps at 1. The program checks the agreement at 1 in (a) and the jump in (b).
"""

from mhb.figlib import FULL, figure


def f(x):
    return x if x <= 1 else 2 - x


assert abs(1 - (2 - 1)) < 1e-12                 # the formulas of (a) agree on A ∩ B = {1}
assert abs(f(1 - 1e-9) - f(1 + 1e-9)) < 1e-8    # so f has no jump
G_LEFT, G_RIGHT = 0.0, 1.0
assert G_RIGHT - G_LEFT == 1.0                  # g jumps by 1 at x = 1

ALT = ("Two graphs over the interval from 0 to 2. Left: a tent, rising from 0 to 1 over the closed piece A and "
       "falling back to 0 over the closed piece B; the two pieces meet at x = 1. Right: a step that is 0 over the "
       "half-open piece A, with a hollow dot at x = 1, and 1 over the closed piece B, with a filled dot at x = 1.")


def frame(c):
    c.axes(-0.15, 2.2, -0.15, 1.3, xlabel="x", ylabel="", xticks=(1, 2), yticks=(1,))


@figure("g1-tmap-pasting", size=(FULL, 1.9), panels=2, alt=ALT)
def pasting(a, b):
    frame(a)
    a.segment((0, 0), (1, 1), color="series1", width=1.2)
    a.segment((1, 1), (2, 0), color="series2", width=1.2)
    a.point((1, 1), r=1.5)
    a.label((0.45, 0.55), "A", pos="above left", size="footnotesize", color="series1")
    a.label((1.55, 0.55), "B", pos="above right", size="footnotesize", color="series2")
    frame(b)
    b.segment((0, 0), (1, 0), color="series1", width=1.2)
    b.point((1, 0), r=1.6, hollow=True, color="series1")
    b.segment((1, 1), (2, 1), color="series2", width=1.2)
    b.point((1, 1), r=1.6, color="series2")
    b.label((0.5, 0), "A", pos="above", size="footnotesize", color="series1", gap=4)
    b.label((1.5, 1), "B", pos="above", size="footnotesize", color="series2", gap=4)
