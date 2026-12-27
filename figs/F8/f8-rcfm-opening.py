"""F8 Chapter 6, fig:rcfm-opening. The graph of p = x^3 - 3x + 1 with the signs of its Sturm chain at -2, 0, 1, 2.

The program builds the Sturm chain by division with remainder over the rationals, checks that it is
x^3 - 3x + 1, 3x^2 - 3, 2x - 1, 9/4, and computes the signs and the number V of changes of sign at the four points.
"""

from fractions import Fraction as Q

from mhb.figlib import FULL, figure

P = [Q(1), Q(-3), Q(0), Q(1)]          # coefficients, lowest first


def ev(c, x):
    return sum(a * x ** i for i, a in enumerate(c))


def deriv(c):
    return [i * c[i] for i in range(1, len(c))]


def rem(a, b):
    a = a[:]
    while len(a) >= len(b):
        f = a[-1] / b[-1]
        k = len(a) - len(b)
        for i, bi in enumerate(b):
            a[i + k] -= f * bi
        a.pop()
        while a and a[-1] == 0:
            a.pop()
    return a


CHAIN = [P, deriv(P)]
while True:
    r = rem(CHAIN[-2], CHAIN[-1])
    if not r:
        break
    CHAIN.append([-a for a in r])
assert CHAIN == [P, [-3, 0, 3], [-1, 2], [Q(9, 4)]]


def sign(v):
    return (v > 0) - (v < 0)


def changes(signs):
    s = [x for x in signs if x != 0]
    return sum(1 for a, b in zip(s, s[1:]) if a != b)


XS = [-2, 0, 1, 2]
SIGNS = {x: [sign(ev(c, Q(x))) for c in CHAIN] for x in XS}
V = {x: changes(SIGNS[x]) for x in XS}
assert V == {-2: 3, 0: 2, 1: 1, 2: 0} and SIGNS[1] == [-1, 0, 1, 1]
ROOTS = (-1.8793852415718, 0.3472963553339, 1.5320888862380)
assert all(abs(float(ev(P, Q(r)))) < 1e-9 for r in ROOTS)

ALT = ("The graph of x cubed minus 3x plus 1 from x = -2.2 to 2.2. It crosses the x axis three times, near -1.88, "
       "0.35 and 1.53. Below the graph is a table with a column for each of x = -2, 0, 1, 2 and a row for each of "
       "p0, p1, p2, p3 and V. The signs are minus, plus, minus, plus at -2; plus, minus, minus, plus at 0; minus, "
       "zero, plus, plus at 1; and plus, plus, plus, plus at 2. The row V reads 3, 2, 1, 0.")

TXT = {1: "+", -1: "-", 0: "0"}


@figure("f8-rcfm-opening", size=(FULL * 0.9, 3.3), aspect="auto", alt=ALT)
def opening(c):
    c.axes(-2.2, 2.2, -3.2, 5.2, xticks=(-2, -1, 1, 2), yticks=(-2, 2, 4), zero="", halo=("x-2",))
    c.function(lambda x: float(ev(P, Q(x))), -2.2, 2.2, n=240)
    for r in ROOTS:
        c.point((r, 0), r=1.9, color="accent")
    rows = ["p_0", "p_1", "p_2", "p_3", "V"]
    y0, dy = -5.0, 1.05
    for i, name in enumerate(rows):
        y = y0 - i * dy - (0.35 if name == "V" else 0)
        c.label((-2.85, y), name, pos="center", size="footnotesize")
        for x in XS:
            t = str(V[x]) if name == "V" else TXT[SIGNS[x][i]]
            c.label((x, y), t, pos="center", size="footnotesize", color="accent" if name == "V" else "ink")
    c.segment((-3.1, y0 - 3.5 * dy), (2.3, y0 - 3.5 * dy), color="muted", width=0.4)
    for x in XS:
        c.helper((x, -3.3), (x, y0 + 0.45))
