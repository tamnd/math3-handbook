---
title: Notes
---

## History

S. Cook, C. Dwork and R. Reischuk introduced the sensitivity, under the name critical complexity, and N. Nisan introduced the block sensitivity in 1989 [@nisan1991]; we follow the account of [@buhrmandewolf2002]. N. Nisan and M. Szegedy proved the bounds of @thm:dsen-nisan-szegedy and @thm:dsen-degree-bs in a paper that appeared in 1994 [@nisanszegedy1994]. They asked whether $\mathrm{bs}(f)$ is at most a power of $s(f)$. F. Chung, Z. Füredi, R. Graham and P. Seymour studied large induced subgraphs of the cube in 1988 [@chungetal1988]. C. Gotsman and N. Linial linked the two questions in 1992 [@gotsmanlinial1992]. P. Hatami, R. Kulkarni and D. Pankratov surveyed the many equivalent forms of the question in 2011 [@hatamikulkarnipankratov2011]. Before 2019 the known bounds were exponential, for example $\mathrm{bs}(f) = O(e^{s(f)} \sqrt{s(f)})$ by C. Kenyon and S. Kutin, as Huang reports. H. Huang answered the question in 2019, after almost thirty years [@huang2019]. The inequality of @thm:dsen-markov is due to A. Markov; his brother V. Markov treated the higher derivatives. Buhrman and de Wolf give the step of @thm:dsen-degree-bs through a theorem of H. Ehlich and K. Zeller and of T. Rivlin and E. Cheney on polynomials that are bounded at the integers [@buhrmandewolf2002].

## Where it goes

Chapter 4 adds noise to the inputs and asks how stable $f$ is. Chapter 5 learns functions whose Fourier weight lies at low degree. Chapter 7 shows that a function with small total influence is close to a junta. The measures of this chapter also have quantum and randomized forms, which [@buhrmandewolf2002] compares with the degree.

## Other books

[@odonnell2014] proves the granularity in Exercise 1.11 and the bound $d 2^{d-1}$ in Theorem 3.4, and its notes to Chapter 3 discuss the degree and the depth. The survey [@buhrmandewolf2002] covers all the measures of this chapter and their quantum forms, with the examples of the table in @sec:dsen-equivalence. In Mathlib, the Archive file Archive/Sensitivity.lean proves Huang's theorem as huang_degree_theorem. The library has Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one for the Chebyshev bound at the points $x \ge 1$, and Matrix.IsHermitian.eigenvalues with Matrix.IsHermitian.trace_eq_sum_eigenvalues for the spectrum of a symmetric matrix [@mathlib2026].
