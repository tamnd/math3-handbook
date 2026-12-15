"""T1, Chapter 4, fig:rcp-history. A time line of quadratic reciprocity from Euler to Lemmermeyer.

The events are spaced evenly, not to scale, with their years: Euler's statement (1783), Legendre's attempt (1785),
Gauss's first proof (1796) and the Disquisitiones (1801), Gauss's third, fourth, fifth and sixth proofs (1808, 1811,
1818), Jacobi's symbol (1837), Eisenstein's lattice proof (1844), Zolotarev's proof by permutations (1872), and
Lemmermeyer's list of 196 proofs (2000). The program checks that the years increase.
"""

from mhb.figlib import FULL, figure

EVENTS = [
    (1783, "Euler states it"),
    (1785, "Legendre, partial proof"),
    (1796, "Gauss, first proof"),
    (1801, "Disquisitiones"),
    (1808, "Gauss, third proof"),
    (1811, "Gauss sums"),
    (1818, "Gauss, fifth and sixth"),
    (1837, "Jacobi symbol"),
    (1844, "Eisenstein, lattice"),
    (1872, "Zolotarev, permutations"),
    (2000, "196 proofs listed"),
]
assert all(a[0] < b[0] for a, b in zip(EVENTS, EVENTS[1:]))

ALT = ("A horizontal time line with eleven evenly spaced marks, not to scale. Above or below each mark are a year and "
       "an event: 1783 Euler states it, 1785 Legendre gives a partial proof, 1796 Gauss's first proof, 1801 the "
       "Disquisitiones, 1808 Gauss's third proof, 1811 Gauss sums, 1818 Gauss's fifth and sixth proofs, 1837 the "
       "Jacobi symbol, 1844 Eisenstein's lattice proof, 1872 Zolotarev's proof by permutations, 2000 a list of 196 "
       "proofs.")


@figure("t1-rcp-history", size=(FULL, 1.5), alt=ALT)
def line(c):
    s = 0.5
    n = len(EVENTS)
    c.segment((-0.2, 0), ((n - 1) * s + 0.2, 0), color="muted", width=0.6)
    for i, (y, what) in enumerate(EVENTS):
        x = i * s
        up = i % 2 == 0
        col = "series2" if "Gauss" in what or y in (1801, 1811) else "series1"
        c.point((x, 0), color=col, r=2.0)
        c.text((x, 0.18 if up else -0.18), str(y), pos="above" if up else "below", size="scriptsize", color=col)
        c.text((x, 0.48 if up else -0.48), what, pos="above" if up else "below", size="tiny")
