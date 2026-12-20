---
title: Notes
---

## History

Baire proved his theorem in his thesis of 1899, for the classification of the limits of continuous functions [@baire1899]. Banach and Steinhaus proved the uniform boundedness principle in 1927 [@banachsteinhaus1927]. Their title was the condensation of singularities, the result of @exr:omap-condensation-1927, and their main example was the divergence of Fourier series. Hellinger and Toeplitz had found the theorem of Section 5.5 in 1910 for infinite matrices, long before Banach used the theorem of Baire in functional analysis [@hellingertoeplitz1910].

Banach proved the bounded inverse theorem in 1929, in the second part of his paper on linear functionals [@banach1929b]. Schauder proved the open mapping theorem in 1930, with the successive approximation of step 2 [@schauder1930c]. Banach's book of 1932 collected these results with the closed graph theorem, and made the theorem of Baire the common tool [@banach1932].

Pólya proved the criterion of @prop:omap-quadrature in 1933, and showed that the Newton-Cotes rules fail for some continuous functions [@polya1933]. Phillips proved in 1940 that $c_0$ is not complemented in $\ell^\infty$ [@phillips1940].

## Where it goes

Section 7.2 uses @prop:omap-weakly-bounded to show that weakly convergent sequences are bounded. Section 8.3 splits the spectrum of an operator into three parts, and the bounded inverse theorem shows that the three parts cover it. Section 12.3 states the open mapping theorem and the uniform boundedness principle for Fréchet spaces, with the same use of Baire.

N12 studies closed operators with a dense domain, such as the derivative and the position operator of Section 5.5, and proves the spectral theorem for them. The proof of the theorem of Baire in G1, Chapter 11, works in each complete metric space, and N3, Chapter 9 applies it to real functions. The numerical analysis volume C1 studies the Gauss rules and proves that their weights are positive.

## Other books

[@brezis2011, Chapter 2] proves the uniform boundedness principle, the open mapping and closed graph theorems, and treats complemented subspaces and unbounded operators. [@folland1999, Section 5.3] proves the three theorems of Baire category for Banach spaces. [@albiackalton2016, Chapter 2] proves that $c_0$ is not complemented in $\ell^\infty$, and that each separable Banach space is a quotient of $\ell^1$.

Mathlib has the Banach-Steinhaus theorem as `banach_steinhaus`, with the bound on the norms as `banach_steinhaus_iSup_nnNorm`, and the open mapping theorem as `ContinuousLinearMap.isOpenMap` [@mathlib2026]. The bounded inverse theorem is `ContinuousLinearEquiv.ofBijective`, and the closed graph theorem is `LinearMap.continuous_of_isClosed_graph`. Closed operators with a domain are `LinearPMap.IsClosed`, the Hellinger-Toeplitz theorem is `LinearMap.IsSymmetric.continuous`, and a complemented subspace is `Submodule.ClosedComplemented`. The lemma `ContinuousLinearMap.closed_complemented_range_of_isCompl_of_ker_eq_bot` uses the bounded inverse theorem. It shows that the range of a one to one operator is closed if it has a closed algebraic complement.
