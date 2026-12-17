"""N10, Chapter 1, fig:orb-doubling. The graphs of the doubling map D(x) = 2x mod 1 and of D^2 and D^3 on [0, 1),
with the diagonal. D^n is 2^n x mod 1, with 2^n branches of slope 2^n, and it meets the diagonal at the 2^n - 1
points k / (2^n - 1), k = 0, ..., 2^n - 2: once, 3 times and 7 times.

The program finds the crossings branch by branch (the branch on [j/2^n, (j+1)/2^n) meets y = x where 2^n x - j = x),
checks that they are the points k/(2^n - 1) and that D^n fixes each of them in exact rational arithmetic.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def D(x):
    return (2 * x) % 1


CROSS = {}
for n in (1, 2, 3):
    m = 2 ** n
    xs = []
    for j in range(m):
        x = Fraction(j, m - 1)
        if Fraction(j, m) <= x < Fraction(j + 1, m):
            xs.append(x)
    assert xs == [Fraction(k, m - 1) for k in range(m - 1)], (n, xs)
    for x in xs:
        y = x
        for _ in range(n):
            y = D(y)
        assert y == x
    CROSS[n] = [float(x) for x in xs]
assert [len(CROSS[n]) for n in (1, 2, 3)] == [1, 3, 7]

ALT = ("Three square graphs on [0, 1) with a dashed diagonal. Left: two parallel steep line segments, the graph of "
       "D, meeting the diagonal once, at 0. Middle: four steeper segments, the graph of D squared, meeting the "
       "diagonal at 0, 1/3 and 2/3. Right: eight segments, the graph of D cubed, meeting it at the seven points k/7.")


@figure("n10-orb-doubling", size=(FULL, 1.95), panels=3, alt=ALT)
def doubling(*cs):
    for c, n in zip(cs, (1, 2, 3)):
        c.view(-0.08, 1.12, -0.08, 1.12)
        c.axes(0, 1, 0, 1, xlabel="x", ylabel="", xticks=[1], yticks=[1], over=0.05)
        c.path([(0, 0), (1, 1)], color="muted", width=style.CTRL, dash="dashed")
        m = 2 ** n
        for j in range(m):
            c.path([(j / m, 0), ((j + 1) / m, 1)], color="ink", width=style.CURVE)
        for x in CROSS[n]:
            c.point((x, x), color="accent", r=1.6)
        c.caption = "$D$" if n == 1 else f"$D^{n}$"
