"""T8, Chapter 6, fig:dbak-mahler. The roots of Lehmer's polynomial and the unit circle.

The roots come from the iteration of Weierstrass. The program checks each root, counts one outside, one inside and eight on the
circle, and checks the Mahler measure 1.17628.
"""

from mhb.figlib import figure

P = [1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1]
z = [(0.4 + 0.9j) ** k for k in range(10)]


def value(x):
    v = 0
    for a in P:
        v = v * x + a
    return v


for _ in range(300):
    for i in range(10):
        w = 1
        for j in range(10):
            if j != i:
                w *= z[i] - z[j]
        z[i] -= value(z[i]) / w
assert max(abs(value(x)) for x in z) < 1e-10
OUT = [x for x in z if abs(x) > 1.001]
IN = [x for x in z if abs(x) < 0.999]
ON = [x for x in z if abs(abs(x) - 1) < 1e-9]
assert (len(OUT), len(IN), len(ON)) == (1, 1, 8)
assert abs(abs(OUT[0]) - 1.17628) < 5e-6 and abs(OUT[0].imag) < 1e-9 and OUT[0].real > 0

ALT = ("The unit circle with ten points. Eight are on the circle, in four pairs of conjugates. On the real axis one point is "
       "inside the circle at 0.85 and one is outside at 1.18.")


@figure("t8-dbak-mahler", size=(3.3, 2.7), alt=ALT)
def plot(c):
    c.view(-1.35, 1.75, -1.22, 1.22)
    c.segment((-1.3, 0), (1.4, 0), color="muted", width=0.5)
    c.segment((0, -1.18), (0, 1.18), color="muted", width=0.5)
    c.circle((0, 0), 1, color="ink", width=0.7)
    for x in ON:
        c.point((x.real, x.imag), color="ink", r=2.2)
    c.point((IN[0].real, 0), color="ink", hollow=True, r=2.2)
    c.point((OUT[0].real, 0), color="accent", r=2.6)
    c.label((OUT[0].real, 0), "1.176", pos="above right", color="accent", size="footnotesize")
    c.label((IN[0].real, 0), "0.850", pos="below left", size="footnotesize")
