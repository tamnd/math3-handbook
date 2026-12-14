"""N1, Chapter 2, fig:seq-epsilon-band. The band of half-width epsilon round the limit, and the index N.

The sequence a_n = (2n + 1)/(n + 1) tends to 2, with |a_n - 2| = 1/(n + 1). (a) For epsilon = 0.25 the terms stay in
the band from 1.75 to 2.25 from N = 4 on. (b) For epsilon = 0.1 they stay in the thinner band from N = 10 on. Terms
before N are grey, the terms from N on are in colour. The method: the program finds the smallest N from the exact
errors and checks that every later term up to n = 200 lies in the band.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style


def a(n):
    return Fraction(2 * n + 1, n + 1)


def first_index(eps):
    n = 1
    while not all(abs(a(m) - 2) < eps for m in range(n, 201)):
        n += 1
    return n


CASES = [(Fraction(1, 4), first_index(Fraction(1, 4))), (Fraction(1, 10), first_index(Fraction(1, 10)))]
assert [N for _, N in CASES] == [4, 10]
NMAX = 16

ALT = ("Two panels, each a plot of the points of a sequence that rises toward the height 2, for n = 1 to 16. A "
       "shaded horizontal band surrounds the line at height 2. In the left panel the band runs from 1.75 to 2.25 and "
       "a dashed vertical line at n = 4 marks where the points enter it for good; in the right panel the band runs "
       "from 1.9 to 2.1 and the dashed line is at n = 10.")


@figure("n1-epsilon-band", size=(FULL, 2.0), panels=2, aspect="auto", alt=ALT)
def epsilon_band(*panels):
    for c, (eps, N) in zip(panels, CASES, strict=True):
        e = float(eps)
        c.axes(0, NMAX + 0.5, 1.3, 2.5, xlabel="n", ylabel="a_n", xticks=[1, 5, 10, 15], yticks=[1.5, 2],
               origin=(0, 1.3))
        c.region([(0, 2 - e), (NMAX + 0.5, 2 - e), (NMAX + 0.5, 2 + e), (0, 2 + e)], color="accent")
        c.segment((0, 2), (NMAX + 0.5, 2), color="muted", width=style.CTRL, dash="dashed")
        c.segment((N, 1.3), (N, 2.45), color="ink", width=style.CTRL, dash="dashed")
        c.label((N, 2.45), f"N = {N}", pos="above", size="footnotesize", gap=1)
        for n in range(1, NMAX + 1):
            c.point((n, float(a(n))), r=1.4, color="accent" if n >= N else "muted")
        c.label((NMAX + 0.5, 2 + e), rf"2 + {e:g}", pos="right", size="footnotesize", gap=2)
        c.label((NMAX + 0.5, 2 - e), rf"2 - {e:g}", pos="right", size="footnotesize", gap=2)
        c.caption = rf"$\varepsilon = {e:g}$"
