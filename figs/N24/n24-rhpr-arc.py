"""N24, Chapter 8, fig:rhpr-arc. The modulus of ((z - 1)/(z + 1))^gamma on the real line for three exponents.

On the segment [-1, 1] the limits from both sides are |(x - 1)/(x + 1)|^gamma e^{+-i pi gamma}, so they have the same modulus.
The program compares this with the branch that is real for real z > 1 at points near the segment.
"""

import cmath

from mhb.figlib import FULL, figure

GAMMAS = ((0.25, r"\gamma = \tfrac14", "series1", "solid"), (0.5, r"\gamma = \tfrac12", "series2", "solid"),
          (-0.5, r"\gamma = -\tfrac12", "series3", "dashed"))
TOP, L = 3.0, 3.0


def power(z, g):
    """The quotient is a negative real number only on the segment, so the principal logarithm is the right branch."""
    return cmath.exp(g * cmath.log((z - 1) / (z + 1)))


def modulus(x, g):
    return abs((x - 1) / (x + 1)) ** g


for _g, *_ in GAMMAS:
    for _x in (-0.6, 0.1, 0.8, -2.0, 2.5):
        for _s in (1e-9j, -1e-9j):
            assert abs(abs(power(_x + _s, _g)) - modulus(_x, _g)) < 1e-6
    _q = power(0.3 + 1e-10j, _g) / power(0.3 - 1e-10j, _g)
    assert abs(_q - cmath.exp(2j * cmath.pi * _g)) < 1e-6

ALT = ("Three curves over the real line from -3 to 3, with the segment from -1 to 1 marked. For gamma = 1/4 and 1/2 the curves "
       "go up without a bound at -1 and go to 0 at 1. For gamma = -1/2 the curve is 0 at -1 and goes up without a bound at 1. "
       "Far away all three are close to 1.")


def smooth(w):
    return w * w * (3 - 2 * w)


def pieces(g):
    """The parts of the curve below the height TOP, with more points near the ends of each part."""
    e = TOP ** (1 / g)                              # |(x - 1)/(x + 1)| = e has the solutions q and 1/q
    q = (1 + e) / (1 - e)
    a, b = sorted((q, 1 / q))
    assert abs(modulus(a, g) - TOP) < 1e-9 and abs(modulus(b, g) - TOP) < 1e-9
    for u, v in ((-L, a), (b, 1), (1, L)) if g > 0 else ((-L, -1), (-1, a), (b, L)):
        xs = [u + (v - u) * smooth(i / 160) for i in range(161)]
        yield [(x, 0.0 if x in (-1, 1) else modulus(x, g)) for x in xs]


@figure("n24-rhpr-arc", size=(FULL * 0.72, 2.5), aspect="auto", alt=ALT)
def arc(c):
    c.axes(-L, L, 0, TOP, xlabel="x", ylabel="", xticks=[-1, 1], yticks=[1, 2], over=0.2, zero="0")
    c.segment((-1, 0), (1, 0), color="ink", width=2.2)
    for g, name, color, dash in GAMMAS:
        for pts in pieces(g):
            c.curve(pts, color=color, width=1.2, dash=dash)
    c.label((-2.95, modulus(-2.95, 0.5)), GAMMAS[1][1], pos="above", size="scriptsize", color="series2", gap=6)
    c.label((-2.4, modulus(-2.4, -0.5)), GAMMAS[2][1], pos="below", size="scriptsize", color="series3", gap=4)
    c.label((2.4, modulus(2.4, 0.25)), GAMMAS[0][1], pos="above", size="scriptsize", color="series1", gap=4)
