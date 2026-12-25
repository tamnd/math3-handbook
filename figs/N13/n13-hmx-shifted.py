"""N13, Chapter 1, fig:hmx-shifted. An interval around 0 and the dyadic grids with the shifts 0 and 1/3.

The end points of generation k are 2^(-k) (j + (-1)^k tau) with tau = 0 or 1/3, here for k = 0, 1, 2, 3. The interval
I = [-0.1, 0.1] holds the end point 0 of each generation for tau = 0. For tau = 1/3 the end points of generation 1 are
j/2 - 1/6, and I lies in [-1/6, 1/3), of length 1/2 < 6 * 0.2. The program works with fractions and asserts that the
end points of each generation are end points of the next one.
"""

from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

I = (Fr(-1, 10), Fr(1, 10))
X0, X1 = Fr(-1), Fr(1)


def ends(k, tau):
    h = Fr(1, 2 ** k)
    return [x for x in (h * (j + (-1) ** k * tau) for j in range(-20, 21)) if X0 <= x <= X1]


def holder(k, tau):
    h = Fr(1, 2 ** k)
    j = (I[0] / h - (-1) ** k * tau).__floor__()
    a = h * (j + (-1) ** k * tau)
    return (a, a + h) if I[1] < a + h else None


for t in (Fr(0), Fr(1, 3)):
    for k in range(3):
        assert set(ends(k, t)) <= set(ends(k + 1, t))
assert all(0 in ends(k, Fr(0)) and holder(k, Fr(0)) is None for k in range(4))
assert holder(1, Fr(1, 3)) == (Fr(-1, 6), Fr(1, 3))
assert holder(2, Fr(1, 3)) is None and holder(3, Fr(1, 3)) is None
assert Fr(1, 3) + Fr(1, 6) == Fr(1, 2) < 6 * (I[1] - I[0])

ALT = ("Two groups of four lines with ticks. In the upper group the ticks are the end points of the dyadic intervals of "
       "length 1, 1/2, 1/4 and 1/8, and 0 is a tick on each line. In the lower group the grid is shifted. A shaded "
       "band around 0 shows the interval I. On the second line of the lower group the interval from -1/6 to 1/3 is "
       "thick, and it holds the band.")


@figure("n13-hmx-shifted", size=(FULL * 0.95, 2.35), aspect="auto", alt=ALT)
def shifted(c):
    a, b = float(I[0]), float(I[1])
    c.region([(a, -5.3), (b, -5.3), (b, 4.0), (a, 4.0)], color="accent", k=0.78)
    c.label((0, 4.0), "I", pos="above", size="scriptsize", color="accent", gap=2)
    for tau, y0 in ((Fr(0), 3.4), (Fr(1, 3), -1.4)):
        for k in range(4):
            y = y0 - k
            c.segment((float(X0) - 0.05, y), (float(X1) + 0.05, y), color="ink", width=0.7)
            for x in ends(k, tau):
                c.tick((float(x), y), direction=(0, 1), length=6, color="ink", width=0.8)
            c.label((float(X0) - 0.05, y), rf"2^{{-{k}}}" if k else "1", pos="left", size="scriptsize", gap=3)
    p, q = (float(x) for x in holder(1, Fr(1, 3)))
    c.segment((p, -2.4), (q, -2.4), color="accent", width=2.4)
    c.label((p, -2.4), r"-\tfrac16", pos="above left", size="scriptsize", color="accent", gap=2)
    c.label((q, -2.4), r"\tfrac13", pos="above right", size="scriptsize", color="accent", gap=2)
    c.label((1.05, 1.9), r"\mathcal{D}", pos="right", size="footnotesize", gap=4)
    c.label((1.05, -2.9), r"\mathcal{D}^{1/3}", pos="right", size="footnotesize", gap=4)
