"""N23, Chapter 2, fig:eums-staircase. The sum f(2) + ... + f(5) and the trapezoids for f(x) = 4/x on [1, 5].

Left: the rectangles over [k-1, k] with the height f(k). The area between them and the graph is
4 ln 5 - 77/15 = 1.304. Right: the chords. The area between them and the graph is 101/15 - 4 ln 5 = 0.296. The program
checks both areas and the third correction (f'(5) - f'(1))/12 = 0.32 of the text.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 4 / x


INTEGRAL = 4 * math.log(5)
STEPS = sum(f(k) for k in range(2, 6))
CHORDS = sum((f(k - 1) + f(k)) / 2 for k in range(2, 6))
assert abs(STEPS - 77 / 15) < 1e-12 and abs(INTEGRAL - STEPS - 1.304) < 5e-4
assert abs(CHORDS - 101 / 15) < 1e-12 and abs(CHORDS - INTEGRAL - 0.296) < 5e-4
assert abs((-4 / 25 + 4) / 12 - 0.32) < 1e-12

ALT = ("Two pictures of the falling curve f(x) = 4/x from x = 1 to x = 5. On the left four rectangles stand under the "
       "curve, with the heights 2, 4/3, 1 and 4/5, and the area between them and the curve is shaded. On the right "
       "four chords join the points of the curve at 1, 2, 3, 4 and 5. The thin area between the chords and the curve "
       "is shaded. It is large only over the first interval.")


@figure("n23-eums-staircase", size=(FULL * 0.98, 2.1), aspect="auto", alt=ALT, panels=2)
def staircase(a, b):
    for c in (a, b):
        c.axes(0, 5.4, 0, 4.4, xlabel="x", ylabel="y", xticks=[1, 2, 3, 4, 5], yticks=[1, 2, 3, 4], over=0.15)
    for k in range(2, 6):
        graph = [(k - 1 + i / 40, f(k - 1 + i / 40)) for i in range(41)]
        a.region(graph + [(k, f(k)), (k - 1, f(k))])
        b.region(graph)
        a.path([(k - 1, 0), (k - 1, f(k)), (k, f(k)), (k, 0)], color="ink", width=0.7)
        b.segment((k - 1, f(k - 1)), (k, f(k)), color="ink", width=0.7)
        b.helper((k - 1, 0), (k - 1, f(k - 1)))
    b.helper((5, 0), (5, f(5)))
    for c in (a, b):
        c.function(f, 1, 5)
        c.label((2.3, f(2.3)), r"y = 4/x", pos="above right", size="scriptsize", color="accent", gap=3)
    b.points([(k, f(k)) for k in range(1, 6)], r=1.4)
