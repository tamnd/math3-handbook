"""F5, Chapter 14, fig:pnp-oracles. One oracle machine with the two oracles of thm:pnp-baker-gill-solovay.

The machine in the middle writes a word on its query tape and gets yes or no in one step. On the left the oracle
A = BH_2, where one query settles a run of 2^(n^k) steps; on the right the oracle B built in stages, where the
witness for 1^n in L_B hides among the 2^n words of length n. The program checks the count that the sketch uses:
bin(2^(n^k)) has n^k + 1 digits.
"""

from f5kit import box

from mhb.figlib import FULL, figure

assert all(len(bin(2 ** (n ** k))) - 2 == n ** k + 1 for n in range(1, 6) for k in range(1, 4))

ALT = ("In the middle a box: oracle machine M with a query tape. Arrows marked query w and yes or no join it to "
       "a box on the left, A = BH_2, one query settles a run of exponential length, P^A = NP^A, and to a box on "
       "the right, B built in stages, the witness hides among 2 to the n words, P^B is not NP^B.")


@figure("f5-pnp-oracles", size=(FULL, 1.6), alt=ALT)
def oracles(c):
    c.view(-0.1, 8.1, -0.55, 1.7)
    box(c, 2.9, 0.55, 5.1, 1.35, "oracle machine $M$", size="footnotesize")
    c.text((4.0, 0.72), "query tape: $w$", size="scriptsize")
    box(c, 0.0, 0.55, 2.0, 1.35, r"$A = \mathrm{BH}_2$", accent=True, size="footnotesize")
    box(c, 6.0, 0.55, 8.0, 1.35, "$B$, built in stages", accent=True, size="footnotesize")
    for x0, x1 in ((2.9, 2.0), (5.1, 6.0)):
        c.arrow((x0, 1.1), (x1, 1.1), width=0.6)
        c.arrow((x1, 0.8), (x0, 0.8), width=0.6)
    c.text((2.45, 1.12), "$w \\in A$?", pos="above", size="scriptsize")
    c.text((2.45, 0.78), "yes, no", pos="below", size="scriptsize")
    c.text((5.55, 1.12), "$w \\in B$?", pos="above", size="scriptsize")
    c.text((5.55, 0.78), "yes, no", pos="below", size="scriptsize")
    c.text((1.0, 0.25), "one query settles", size="scriptsize")
    c.text((1.0, -0.02), "an exponential run", size="scriptsize")
    c.text((1.0, -0.38), r"$\mathrm{P}^A = \mathrm{NP}^A$", size="footnotesize")
    c.text((7.0, 0.25), "the witness hides", size="scriptsize")
    c.text((7.0, -0.02), "among $2^n$ words", size="scriptsize")
    c.text((7.0, -0.38), r"$\mathrm{P}^B \ne \mathrm{NP}^B$", size="footnotesize")
