"""D15, Chapter 5, fig:rwg-series. The series rule, the parallel rule, and the cycle C_4 with a chord.

The program checks the right panel twice with fractions: by the two rules, 1/(1/2 + 1/2 + 1) = 1/2, and by the
commute time identity, C(0, 2) = H(0, 2) + H(2, 0) = 5/2 + 5/2 = 5 = 2m R(0, 2) with m = 5 edges.
"""

from fractions import Fraction

from mhb.figlib import figure, style

R_SER = Fraction(1, 1) + Fraction(1, 1)
R02 = 1 / (1 / R_SER + 1 / R_SER + Fraction(1))
assert R02 == Fraction(1, 2)
H02 = Fraction(5, 2)
assert 2 * H02 == 2 * 5 * R02

ALT = ("Three small pictures side by side. Left: a wire with two resistors, r1 and r2, one after the other, and below "
       "it the sum r1 + r2. Middle: two wires side by side between the same two ends, one with the resistor r1 and "
       "one with r2, and below them (1/r1 + 1/r2)^(-1). Right: the cycle on the vertices 0, 1, 2, 3 with a colored "
       "chord from 0 to 2. The path through 1 and the path through 3 are drawn in a second color and marked 2 ohm, "
       "the chord is marked 1 ohm, and below is R(0, 2) = 1/2.")


W, H = 0.36, 0.16


def resistor(c, x, y, name, pos):
    """A resistor as a box of width W centred at (x, y), on a horizontal wire."""
    c.path([(x - W / 2, y - H / 2), (x + W / 2, y - H / 2), (x + W / 2, y + H / 2), (x - W / 2, y + H / 2)],
           closed=True, width=style.VECTOR)
    c.label((x, y), name, pos=pos, size="footnotesize", gap=5.0)


def wire(c, x0, x1, y, boxes):
    """A horizontal wire from x0 to x1 at height y, broken at the boxes centred at the given x."""
    xs = [x0]
    for b in boxes:
        xs += [b - W / 2, b + W / 2]
    xs.append(x1)
    for i in range(0, len(xs), 2):
        c.segment((xs[i], y), (xs[i + 1], y), width=style.VECTOR)


@figure("d15-rwg-series", size=(0.8 * 5.3, 1.6), aspect="equal", alt=ALT)
def draw(c):
    # Left: series.
    wire(c, 0.0, 2.0, 0.0, [0.5, 1.5])
    resistor(c, 0.5, 0.0, "r_1", "above")
    resistor(c, 1.5, 0.0, "r_2", "above")
    for x in (0.0, 1.0, 2.0):
        c.point((x, 0.0), r=1.9)
    c.label((1.0, -0.98), "r_1 + r_2", pos="center", size="footnotesize")
    # Middle: parallel.
    a, b = 2.6, 4.2
    c.segment((a, 0.0), (a + 0.25, 0.0), width=style.VECTOR)
    c.segment((b - 0.25, 0.0), (b, 0.0), width=style.VECTOR)
    for x in (a + 0.25, b - 0.25):
        c.segment((x, -0.35), (x, 0.35), width=style.VECTOR)
    wire(c, a + 0.25, b - 0.25, 0.35, [(a + b) / 2])
    wire(c, a + 0.25, b - 0.25, -0.35, [(a + b) / 2])
    resistor(c, (a + b) / 2, 0.35, "r_1", "above")
    resistor(c, (a + b) / 2, -0.35, "r_2", "below")
    for x in (a, b):
        c.point((x, 0.0), r=1.9)
    c.label(((a + b) / 2, -0.98), r"\bigl(\tfrac{1}{r_1} + \tfrac{1}{r_2}\bigr)^{-1}", pos="center", size="footnotesize")
    # Right: the cycle C_4 with the chord 02.
    P = [(4.8, 0.0), (5.45, 0.55), (6.1, 0.0), (5.45, -0.55)]
    for i in range(4):
        c.segment(P[i], P[(i + 1) % 4], color="series2", width=style.CURVE)
    c.segment(P[0], P[2], color="series1", width=style.CURVE)
    for v, pos in zip(range(4), ["left", "above", "right", "below"]):
        c.point(P[v], r=2.2)
        c.label(P[v], str(v), pos=pos, size="footnotesize", gap=4.0)
    c.label((5.125, 0.275), r"2\,\Omega", pos="above left", color="series2", size="footnotesize", gap=3.0)
    c.label((5.125, -0.275), r"2\,\Omega", pos="below left", color="series2", size="footnotesize", gap=3.0)
    c.label((5.62, 0.0), r"1\,\Omega", pos="above", color="series1", size="footnotesize", gap=3.0)
    c.label((5.45, -0.98), r"R(0, 2) = \tfrac{1}{2}", pos="center", size="footnotesize")
