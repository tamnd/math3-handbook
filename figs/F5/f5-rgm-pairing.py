"""F5, Chapter 1, fig:rgm-pairing. The pairing of F1 as a walk, and the program that walks it (alg:rgm-pair).

Left: the point (m, n) carries its number pi(m, n) = T(m + n) + n. The walk goes up each diagonal m + n = d from
(d, 0) to (0, d), then jumps to (d + 1, 0); the z-th point of the walk is the pair with the number z. Right: the
program UnpairFst holds the point in R0 and R2 and takes z steps of the walk, one for each unit of R1. The program checks
the numbers on the grid against T(m + n) + n, checks that the walk visits them in the order 0, 1, 2, ..., and checks
that UnpairFst ends with R0 = m and R2 = n for z <= 40; on z = 7 it halts with 2 after 47 steps.
"""

from f5kit import UNPAIR, T, pair, run, show, trace, unpair

from mhb.figlib import FULL, figure

D = 4
p, walk = (0, 0), []
for z in range(T(D + 1)):
    assert pair(*p) == z and unpair(z) == p
    walk.append(p)
    p = (p[0] - 1, p[1] + 1) if p[0] > 0 else (p[1] + 1, 0)
for z in range(41):
    tr = trace(UNPAIR, z)
    assert (tr[-1][1][0], tr[-1][1][2]) == unpair(z)
assert run(UNPAIR, 7) == (True, 47, 2)

ALT = ("Left: the points (m, n) with m + n at most 4, each with its number; arrows walk up each diagonal from the m "
       "axis to the n axis and then jump to the next diagonal. Right: the nine instructions of UnpairFst, with "
       "instructions 2 to 4 marked m > 0, step to (m - 1, n + 1), and 5 to 8 marked m = 0, step to (n + 1, 0).")


@figure("f5-rgm-pairing", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.15), share=False, alt=ALT)
def pairing(a, b):
    a.view(-0.6, 5.0, -0.6, 4.7)
    a.axes(0, 4.4, 0, 4.4, xlabel="m", ylabel="n", xticks=range(5), yticks=range(5), zero="")
    for z in range(len(walk) - 1):
        (m0, n0), (m1, n1) = walk[z], walk[z + 1]
        same = m0 + n0 == m1 + n1
        a.arrow((m0 + 0.18 * (m1 - m0), n0 + 0.18 * (n1 - n0)), (m0 + 0.82 * (m1 - m0), n0 + 0.82 * (n1 - n0)),
                width=0.5, color="accent" if same else "muted", dash="solid" if same else "dashed")
    for z, (m, n) in enumerate(walk):
        a.point((m, n), r=1.4)
        a.label((m, n), str(z), pos="below left" if m == 1 and n in (1, 2) else "above right", size="footnotesize",
                gap=1.2, halo=True)
    b.view(-0.2, 3.6, -0.15, 2.6)
    b.text((0.0, 2.45), "UnpairFst: $z$ in $R_1$, the point in $R_0, R_2$", pos="right", size="footnotesize",
           color="accent")
    for i, ins in enumerate(UNPAIR):
        b.label((0.0, 2.15 - 0.26 * i), rf"{i + 1}\quad \mathrm{{{ins[0]}}}"
                + (f"({', '.join(map(str, ins[1:]))})" if len(ins) > 1 else ""), pos="right", size="small")
    b.brace((1.5, 2.15 - 0.26 * 1 + 0.1), (1.5, 2.15 - 0.26 * 3 - 0.1))
    b.label((1.65, 2.15 - 0.26 * 2), r"m > 0\text{: } (m - 1, n + 1)", pos="right", size="footnotesize")
    b.brace((1.5, 2.15 - 0.26 * 4 + 0.1), (1.5, 2.15 - 0.26 * 7 - 0.1))
    b.label((1.65, 2.15 - 0.26 * 5.5), r"m = 0\text{: } (n + 1, 0)", pos="right", size="footnotesize")
