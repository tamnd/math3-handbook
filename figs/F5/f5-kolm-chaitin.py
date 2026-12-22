"""F5, Chapter 12, fig:kolm-chaitin. Chaitin's incompleteness theorem, as a schematic.

The values C(x) for |x| = n lie below the line n + c; more than half of them are at least n - 1, since fewer than
2^(n-1) programs are shorter than n - 1 (thm:kolm-incompressible with c = 1, checked below). The theorems of T of the
form C(x) > L all have L < L_T. The plot is a schematic: it shows lines, not computed values of C.
"""

from mhb.figlib import FULL, figure, tint

for n in range(1, 64):
    assert 2 ** (n - 1) - 1 < 2 ** n / 2

C, LT, NMAX = 2.0, 4.0, 14.0

ALT = ("A schematic plot of C(x) against the length n. A band between the line n - 1 and the line n + c is shaded: "
       "more than half of the strings of each length lie in it. A horizontal line at the height L_T crosses the "
       "band. Below it, the region where the theory T can prove statements C(x) > L. Above it, true statements "
       "C(x) > L_T that T cannot prove.")


@figure("f5-kolm-chaitin", size=(FULL * 0.9, 1.9), alt=ALT)
def chaitin(c):
    c.view(-0.9, 21.5, -0.7, NMAX + C + 1.2)
    c.path([(0, 0), (NMAX + 0.6, 0)], color="ink", width=0.4, arrow="->")
    c.path([(0, 0), (0, NMAX + C + 0.6)], color="ink", width=0.4, arrow="->")
    c.label((NMAX + 0.6, 0), "n", pos="right", size="footnotesize")
    c.label((0, NMAX + C + 0.6), "C(x)", pos="right", size="footnotesize")
    c.region([(0, 0), (1, 0), (NMAX, NMAX - 1), (NMAX, NMAX + C), (0, C)], color="accent", k=0.85)
    c.segment((0, C), (NMAX, NMAX + C), color="ink", width=0.6)
    c.label((NMAX - 3, NMAX - 3 + C), "n + c", pos="above left", size="scriptsize")
    c.segment((1, 0), (NMAX, NMAX - 1), color="ink", width=0.6, dash="dashed")
    c.label((NMAX - 6, NMAX - 7), "n - 1", pos="below right", size="scriptsize")
    c.brace((NMAX + 0.3, NMAX + C), (NMAX + 0.3, NMAX - 1), label=r"\text{more than half}", size="scriptsize",
            color="accent")
    c.region([(0, 0), (NMAX, 0), (NMAX, LT), (0, LT)], color="muted", k=0.85)
    c.segment((0, LT), (NMAX, LT), color="accent", width=0.9)
    c.label((NMAX, LT), "L_T", pos="right", size="scriptsize", color="accent")
    c.label((9.6, LT / 2), r"T \text{ proves } C(x) > L \text{ only here}", pos="center", size="scriptsize", halo=True)
    c.arrow((NMAX + 1.2, LT + 2.2), (9.0, 9.4), color="muted", width=0.5)
    c.label((NMAX + 1.2, LT + 2.2), r"\text{true, unprovable in } T", pos="right", size="scriptsize", color="muted")
