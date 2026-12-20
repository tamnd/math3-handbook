"""T4, Chapter 9, fig:isog-i-action.

The endomorphism [i] of y^2 = x^3 - x on the square torus C/Lambda, Lambda = Z + Zi (scaled so that the period is
1). Multiplication by i turns the fundamental square by a quarter turn about 0. On the four points of order
dividing 2 it fixes 0 and (1 + i)/2, and swaps 1/2 and i/2; on the curve these are O, (0, 0), and the pair (1, 0),
(-1, 0), since [i](x, y) = (-x, iy). The kernel of 1 + [i] is {0, (1 + i)/2}.

The method: the program checks that i * z is congruent modulo Lambda to the claimed point for each half period,
and that (1 + i) z lies in Lambda exactly for z = 0 and (1 + i)/2.
"""

from mhb.figlib import figure

HALF = [0, 0.5, 0.5j, 0.5 + 0.5j]


def red(z):
    return complex(z.real % 1, z.imag % 1)


assert red(1j * 0.5) == 0.5j and red(1j * 0.5j) == 0.5 and red(1j * (0.5 + 0.5j)) == 0.5 + 0.5j
assert [z for z in HALF if red((1 + 1j) * z) == 0] == [0, 0.5 + 0.5j]

ALT = ("A unit square with corners 0, 1, 1 + i and i, and its quarter turn about 0, a dashed square with corners "
       "0, i, -1 + i and -1. A curved arrow at 0 is labelled times i. Four dots mark 0, 1/2, i/2 and (1 + i)/2. "
       "A double arrow between 1/2 and i/2 shows that they swap; the dots at 0 and (1 + i)/2 are ringed.")


@figure("t4-isog-i-action", size=(3.4, 2.3), aspect="equal", alt=ALT)
def iaction(c):
    c.view(-1.35, 1.45, -0.35, 1.35)
    c.region([(0, 0), (1, 0), (1, 1), (0, 1)], color="series1", k=0.88, edge="series1")
    c.polygon([(0, 0), (0, 1), (-1, 1), (-1, 0)], color="series2", dash="dashed")
    c.arc((0, 0), 0.2, 10, 80, arrow="->", width=0.6)
    c.label((0.17, 0.17), r"\cdot i", pos="above right", size="small")
    for z, name, pos in [(0, "0", "below right"), (0.5, r"\tfrac12", "below"), (0.5j, r"\tfrac{i}{2}", "left"),
                         (0.5 + 0.5j, r"\tfrac{1 + i}{2}", "above right")]:
        c.point((z.real, z.imag), name, pos=pos, r=1.8)
    for z in (0, 0.5 + 0.5j):
        c.circle((z.real, z.imag), 0.07, color="ink", width=0.6)
    c.path([(0.47, 0.06), (0.3, 0.3), (0.06, 0.47)], arrow="<->", smooth=True, width=0.5, color="muted")
    c.label((1, 0), "1", pos="below")
    c.label((0, 1), "i", pos="above")
