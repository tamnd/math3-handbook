"""N16, Chapter 1, fig:mps-opening. The orbit of 0.1 under x -> 2x mod 1 in floating point and in exact fractions.

The program computes both orbits over 70 steps. It asserts that the floating point orbit is 0 from step 55 on and not
before, that it equals the exact orbit of the stored number, and that the exact orbit of 1/10 has the period 4 from
its second point on.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

N = 70


def orbit(x):
    out = [x]
    for _ in range(N):
        x = 2 * x % 1
        out.append(x)
    return out


FLOAT, EXACT = orbit(0.1), orbit(Fr(1, 10))
STORED = orbit(Fr(0.1))
assert all(Fr(a) == b for a, b in zip(FLOAT, STORED))
assert all(x == 0 for x in FLOAT[55:]) and all(x != 0 for x in FLOAT[:55])
assert EXACT[1:5] == [Fr(1, 5), Fr(2, 5), Fr(4, 5), Fr(3, 5)]
assert all(EXACT[n] == EXACT[n + 4] for n in range(1, N - 4))
assert max(abs(float(a) - b) for a, b in zip(EXACT[:46], FLOAT)) < 0.01

ALT = ("Two graphs of 70 steps, one above the other. In the upper graph the points repeat the heights 0.2, 0.4, 0.8 "
       "and 0.6, become irregular near step 50, and lie on 0 from step 55 on. In the lower graph the four heights "
       "repeat up to the last step.")


@figure("n16-mps-opening", size=(FULL * 0.95, 3.0), panels=2, cols=1, share=True, aspect="auto", alt=ALT)
def opening(upper, lower):
    for c, pts, name in ((upper, FLOAT, "floating point"), (lower, EXACT, "exact")):
        c.axes(0, N + 2.5, 0, 1, xlabel="n", ylabel="", xticks=[10, 20, 30, 40, 50, 60, 70], yticks=[0.5, 1],
               yticklabels=["0.5", "1"], over=0.0)
        c.polyline([(n, float(x)) for n, x in enumerate(pts)], color="light", width=0.6)
        for n, x in enumerate(pts):
            c.point((n, float(x)), color="accent" if c is upper else "ink", r=1.2)
        c.text((N, 1.08), name, pos="above left", size="scriptsize")
    upper.segment((55, 0), (55, 1.0), color="muted", width=0.6, dash="dashed")
    upper.text((55.5, 0.72), "0 from step 55 on", pos="right", size="scriptsize")
