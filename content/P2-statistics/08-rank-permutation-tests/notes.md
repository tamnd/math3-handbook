---
title: Notes
---

## History

Arguments from symmetry are older than the word statistics. In 1710 John Arbuthnot noted that the London records showed more boys than girls christened in each of 82 years in a row. If each year were a fair coin, this has the chance $2^{-82}$, and he took it as evidence of design [@arbuthnot1710]. In modern terms he ran a sign test.

Spearman proposed in 1904 to measure the association of two things by the correlation of their ranks [@spearman1904]. Kendall gave his coefficient $\tau$, built from concordant and discordant pairs, in 1938, and he studied its null law [@kendall1938].

Fisher put the permutation argument at the base of the design of experiments in 1935 [@fisher1935]. His Chapter II is the lady who claims to tell whether the milk or the tea went first into the cup. Of the 70 ways to pick 4 cups out of 8, only one is all correct, and the random order of the cups makes the 70 equally likely. Section 21 returns to Darwin's 15 pairs of crossed and self-fertilized maize. Fisher gave each difference both signs and counted 863 of the $2^{15} = 32768$ sign patterns with a sum at least as large as the observed one, a one-sided p-value of 2.6% [@fisher1935, Section 21]. The $t$ test gave nearly the same answer, and Fisher read this as support for the $t$ test. Pitman showed in 1937 how to apply such tests to samples from any population, and computed the moments of the permutation distribution [@pitman1937].

Kolmogorov found in 1933 the limit law of $\sqrt n \, D_n$ [@kolmogorov1933b]. Smirnov extended it to two samples, and in 1948 he published a table of the limit law [@smirnov1948].

Frank Wilcoxon published both of his tests in a four-page paper in 1945, for two samples of the same size and for paired data. He found the exact probabilities by counting and gave midranks for ties [@wilcoxon1945]. Mann and Whitney allowed unequal sizes in 1947. They wrote the test with the count $U$, found its null law by a recursion, gave tables up to 8 values per sample, and proved its asymptotic normality [@mann1947]. Kruskal and Wallis extended the rank-sum test to several samples in 1952, with the chi-squared approximation and a long history of rank methods [@kruskal1952].

The doubt about rank tests was their cost: they seemed to waste the information in the sizes of the values. In 1956 Hodges and Lehmann proved that the Wilcoxon test never needs more than $\frac{125}{108}$ times the observations of the $t$ test, and the same for the Kruskal-Wallis test against the $F$ test [@hodges1956]. In 1963 they turned rank tests into estimators, among them the median of the Walsh averages [@hodges1963].

## Where it goes

Chapter 9 tests by resampling from a law that satisfies the hypothesis, and compares the bootstrap test with the permutation test of this chapter. Chapter 11 tests the equality of several means with the $F$ test, the normal-theory companion of the Kruskal-Wallis test. P7 gives the asymptotic theory behind @def:perm-are: local alternatives, contiguity and the projection of rank statistics onto sums of independent terms. In genomics and neuroscience, permutation tests over thousands of hypotheses control the error rate of the whole family. In machine learning, a permutation test checks whether a classifier does better than chance, and permuting one input at a time measures the importance of that input.

## Further reading

Lehmann's book treats the tests of this chapter, their estimators and their efficiency, with many examples [@lehmann2006]. For the theory of asymptotic relative efficiency, see van der Vaart (1998), Chapter 14, on Pitman efficiency, and Chapter 13 on rank statistics [@vandervaart1998].

## Lean

@thm:perm-ranks-uniform is a statement about the uniform law on `Equiv.Perm (Fin n)`. Its size is given by `Fintype.card_perm`, $n!$. The plan named the uniform law `PMF.uniformOfFintype`, but Mathlib now marks that name as deprecated, since 2026-10-04, in favour of `MeasureTheory.Measure.uniformOfFinset` applied to `Finset.univ`. The module `Math3/P2/Ch08RankTests.lean` will state @thm:perm-ranks-uniform and @thm:perm-exact-level with this measure. It will prove @thm:perm-signed-rank-null by induction on $n$, with the generating function as a polynomial. Mathlib has no Kolmogorov limit law, so @eq:perm-kolmogorov stays informal.
