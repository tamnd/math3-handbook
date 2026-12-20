"""T4, Chapter 10, fig:cmul-class-one.

The roots tau_f of the 13 reduced forms with h(D) = 1, in the fundamental domain F (shaded). The eight with D odd
are the forms [1, 1, (1 - D)/4], with roots (-1 + sqrt(D))/2 on the left edge Re tau = -1/2, from omega for
D = -3 up to height sqrt(163)/2 = 6.38 for D = -163. The five with D even are [1, 0, -D/4], with roots
sqrt(D/4) on the imaginary axis, from i up to sqrt(-7).

The method: the program finds the discriminants -200 <= D <= -3 with exactly one primitive reduced form,
checks that these are the 13 of the text, and places each root.
"""

import math

from mhb.figlib import figure


def reduced(D):
    out = []
    a = 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a):
                continue
            c = (b * b - D) // (4 * a)
            if c < a or (a == c and b < 0):
                continue
            if math.gcd(math.gcd(a, abs(b)), c) == 1:
                out.append((a, b, c))
        a += 1
    return out


ONE = {}
for D in range(-200, -2):
    if D % 4 in (0, 1):
        f = reduced(D)
        if len(f) == 1:
            ONE[D] = f[0]
assert sorted(ONE, reverse=True) == [-3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163]
ROOT = {D: complex(-b / (2 * a), math.sqrt(-D) / (2 * a)) for D, (a, b, c) in ONE.items()}
ODD = [D for D in ONE if D % 2]
EVEN = [D for D in ONE if D % 2 == 0]
assert len(ODD) == 8 and len(EVEN) == 5
assert all(ONE[D][:2] == (1, 1) and abs(ROOT[D].real + 0.5) < 1e-12 for D in ODD)
assert all(ONE[D][:2] == (1, 0) and ROOT[D].real == 0 for D in EVEN)
assert abs(ROOT[-3] - complex(-0.5, math.sqrt(3) / 2)) < 1e-12
assert abs(ROOT[-163].imag - 6.38) < 5e-3 and abs(ROOT[-4] - 1j) < 1e-12
assert abs(max(ROOT[D].imag for D in EVEN) - math.sqrt(7)) < 1e-12

ALT = ("A tall shaded strip above the unit arc between Re tau = -1/2 and 1/2. Eight dots on the left edge, "
       "labelled -3, -7, -11, -19, -27, -43, -67 and -163, rise to height 6.38. Five dots on the imaginary axis, "
       "labelled -4, -8, -12, -16 and -28, rise from i to height 2.65.")


@figure("t4-cmul-class-one", size=(3.2, 3.5), aspect="auto", alt=ALT)
def class_one(c):
    top = 6.75
    c.view(-1.05, 1.0, -0.2, 7.2)
    arc = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in range(60, 121)]
    c.region([(0.5, top)] + arc + [(-0.5, top)], color="muted")
    c.path(arc, color="muted", width=0.6)
    c.axes(-0.7, 0.7, 0, 6.7, xlabel=r"\operatorname{Re}\tau", ylabel="", xticks=(-0.5, 0.5),
           yticks=(), xticklabels=("-1/2", "1/2"), zero="", over=0.12)
    for D in ODD:
        z = ROOT[D]
        c.point((z.real, z.imag), color="series1")
        c.label((z.real, z.imag), str(D), pos="left", size="small")
    for D in EVEN:
        z = ROOT[D]
        c.point((z.real, z.imag), color="series2")
        c.label((z.real, z.imag), str(D), pos="above right" if D == -4 else "right", size="small")
