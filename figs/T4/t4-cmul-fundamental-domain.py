"""T4, Chapter 10, fig:cmul-fundamental-domain.

The roots tau_f = (-b + sqrt(D))/(2a) of the 132 primitive reduced forms [a, b, c] of the 50 discriminants
-100 <= D <= -3, in the fundamental domain F (shaded). The marker shows a: 50 forms have a = 1, 32 have a = 2,
30 have a = 3, 15 have a = 4 and 5 have a = 5. The highest root is 5i, for [1, 0, 25]. 38 roots lie on the left
edge Re tau = -1/2 and 11 on the arc |tau| = 1.

The method: for each D the program runs over |b| <= a <= sqrt(|D|/3), keeps the forms with c = (b^2 - D)/(4a)
an integer, |b| <= a <= c, b >= 0 when |b| = a or a = c, and gcd(a, b, c) = 1, and counts as in the caption.
The two axes have different scales, so the arc |tau| = 1 looks like part of an ellipse.
"""

import math

from mhb.figlib import WIDE, figure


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


DISCS = [D for D in range(-100, -2) if D % 4 in (0, 1)]
FORMS = [(D, f) for D in DISCS for f in reduced(D)]
assert len(DISCS) == 50 and len(FORMS) == 132
COUNT = [sum(1 for _, f in FORMS if f[0] == k) for k in range(1, 6)]
assert COUNT == [50, 32, 30, 15, 5]


def root(D, f):
    a, b, _ = f
    return complex(-b / (2 * a), math.sqrt(-D) / (2 * a))


ROOTS = [(f[0], root(D, f)) for D, f in FORMS]
assert len({(round(z.real, 9), round(z.imag, 9)) for _, z in ROOTS}) == 132
TOP = max(ROOTS, key=lambda t: t[1].imag)[1]
assert abs(TOP - 5j) < 1e-12 and (-100, (1, 0, 25)) in FORMS
assert sum(1 for _, z in ROOTS if abs(z.real + 0.5) < 1e-12) == 38
assert sum(1 for _, z in ROOTS if abs(abs(z) - 1) < 1e-12) == 11
assert all(-0.5 - 1e-12 <= z.real <= 0.5 and abs(z) >= 1 - 1e-12 for _, z in ROOTS)

ALT = ("A tall shaded strip between Re tau = -1/2 and 1/2, above the arc of the unit circle. 132 dots in five "
       "marker styles fill it, crowded near the bottom and thinning upward; many sit on the left edge and on the "
       "arc. The highest dot is at 5i.")

STYLE = {1: ("series1", False), 2: ("series2", False), 3: ("series3", True), 4: ("series4", False),
         5: ("series5", True)}


@figure("t4-cmul-fundamental-domain", size=(WIDE, 3.5), aspect="auto", alt=ALT)
def fundamental(c):
    top = 5.3
    c.view(-1.15, 1.0, -0.15, 5.55)
    arc = [(math.cos(math.radians(t)), math.sin(math.radians(t))) for t in range(60, 121)]
    c.region([(0.5, top)] + arc + [(-0.5, top)], color="muted")
    c.path([(-0.5, top), (-0.5, math.sqrt(3) / 2)], color="muted", width=0.6)
    c.path([(0.5, top), (0.5, math.sqrt(3) / 2)], color="muted", width=0.6, dash="dashed")
    c.path(arc, color="muted", width=0.6)
    c.axes(-0.75, 0.75, 0, 5.2, xlabel=r"\operatorname{Re}\tau", ylabel=r"\operatorname{Im}\tau",
           xticks=(-0.5, 0, 0.5), yticks=(1, 2, 3, 4, 5), xticklabels=("-1/2", "0", "1/2"), origin=(-0.75, 0), over=0.1)
    for a, z in ROOTS:
        col, hollow = STYLE[a]
        c.point((z.real, z.imag), color=col, hollow=hollow, r=1.5)
    for k in range(1, 6):
        col, hollow = STYLE[k]
        y = 4.9 - 0.32 * (k - 1)
        c.point((0.7, y), color=col, hollow=hollow, r=1.5)
        c.label((0.7, y), f"a = {k}", pos="right", size="small")
