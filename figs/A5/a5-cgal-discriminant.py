"""A5, Chapter 10, fig:cgal-discriminant. The sign of the discriminant of x^3 + px + q on the (p, q) plane.

The discriminant is -4p^3 - 27q^2. It vanishes on the cusp 4p^3 + 27q^2 = 0, that is q = +-2(-p/3)^(3/2) for
p <= 0. Inside the cusp it is positive and the cubic has three real roots; outside it is negative and the cubic has
one. The program checks the sign and the number of real roots at the marked points: x^3 - 3x + 1 (81),
x^3 - 7x + 7 (49), x^3 - 2 (-108) and x^3 + x + 1 (-31), and that a point of the cusp gives a double root.
"""

import numpy as np

from mhb.figlib import figure


def disc(p, q):
    return -4 * p**3 - 27 * q**2


def real_roots(p, q):
    r = np.roots([1, 0, p, q])
    return sum(1 for z in r if abs(z.imag) < 1e-9)


PTS = {(-3, 1): ("x^3 - 3x + 1", 81), (-7, 7): ("x^3 - 7x + 7", 49), (0, -2): ("x^3 - 2", -108),
       (1, 1): ("x^3 + x + 1", -31)}
for (p, q), (_, d) in PTS.items():
    assert disc(p, q) == d
    assert real_roots(p, q) == (3 if d > 0 else 1)
# On the cusp, p = -3t^2 and q = 2t^3: x^3 - 3t^2 x + 2t^3 = (x - t)^2 (x + 2t).
t = 1.3
assert abs(disc(-3 * t * t, 2 * t**3)) < 1e-9 and np.allclose(np.polyval([1, 0, -3 * t * t, 2 * t**3], t), 0)

ALT = ("The p q plane with p from minus 8 to 2 and q from minus 8 to 8. A curve with a cusp at the origin opens "
       "to the left: q equals plus or minus 2 times minus p over 3 to the power 3 over 2. The region inside it is "
       "shaded and marked 'discriminant positive, three real roots'; outside is 'discriminant negative, one real "
       "root'. Four points are marked: x cubed minus 3 x plus 1 at (minus 3, 1) and x cubed minus 7 x plus 7 at "
       "(minus 7, 7), both inside; x cubed minus 2 at (0, minus 2) and x cubed plus x plus 1 at (1, 1), outside.")

S = 0.5  # the q axis is drawn at half scale


@figure("a5-cgal-discriminant", size=(4.4, 3.2), alt=ALT)
def plane(c):
    ts = np.linspace(0, 1.55, 80)
    up = [(-3 * t * t, 2 * t**3 * S) for t in ts]
    lo = [(-3 * t * t, -2 * t**3 * S) for t in ts]
    c.region(list(reversed(up)) + lo, color="accent", k=0.85)
    c.axes(-8, 2, -8 * S, 8 * S, xlabel="p", ylabel="q", xticks=(-6, -3, 0), yticks=(),
           xticklabels=("-6", "-3", ""))
    for v in (-6, -3, 3, 6):
        c.tick((0, v * S), direction=(1, 0))
        c.label((0, v * S), str(v), pos="right", size="scriptsize", color="muted")
    c.curve(up, color="accent")
    c.curve(lo, color="accent")
    for (p, q), (name, d) in PTS.items():
        c.point((p, q * S))
        side = {(-3, 1): "below", (-7, 7): "left", (0, -2): "left", (1, 1): "above right"}[(p, q)]
        # The label of (-7, 7) sits left of the shaded region, which ends at p = -3 * 1.55^2 = -7.21.
        at = (-7.45, q * S) if (p, q) == (-7, 7) else (p, q * S)
        c.label(at, name, pos=side, size="scriptsize")
    c.text((-5.3, -1.0), "$\\Delta > 0$: three real roots", pos="center", size="footnotesize", color="accent")
    c.text((-4.0, -3.4), "$\\Delta < 0$: one real root", pos="center", size="footnotesize")
