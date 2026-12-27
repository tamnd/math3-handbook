---
title: Notes
---

## History

Fredholm solved the integral equations of the second kind with a continuous kernel in 1903, by series of determinants [@fredholm1903]. @exr:fred-fredholm1903 follows his determinant. In 1904 Hilbert derived these series as limits of finite linear systems. He also treated the symmetric kernels, and expanded functions in their eigenfunctions [@hilbert1904]. Riesz studied the equation $x - T x = y$ for a compact $T$ on the continuous functions with the maximum norm, with no inner product [@riesz1918]. His lemma on almost orthogonal elements gives the theory of Section 9.4.

Schauder proved in 1930 that the adjoint of a compact operator is compact [@schauder1930b], and in the same volume he proved his fixed point theorem [@schauder1930]. Nyström replaced the integral by a quadrature rule in the same year [@nystrom1930]. Aronszajn and Smith found the invariant subspaces of compact operators in 1954 [@aronszajnsmith1954], and Lomonosov extended their result in 1973 [@lomonosov1973]. In the same year Enflo built a separable Banach space without the approximation property [@enflo1973]. [@pietsch2007] tells the history of compact and Fredholm operators.

## Where it goes

Chapter 10 proves the spectral theorem for compact self-adjoint operators. It diagonalizes $K$ with the eigenfunctions $\sin(n \pi x)$ of Section 9.6, and reads the Fredholm alternative off the eigenvalues. Its last section links the alternative of Section 9.5 to the boundary value problems of N4. N1 proved that a continuous map of a closed interval into itself has a fixed point (@prop:fixed-point-interval). This is Brouwer's theorem for $n = 1$, and Section 9.8 takes it to infinite dimension.

## Other books

[@brezis2011, Chapter 6] treats compact operators, the Riesz-Fredholm theory and the spectrum of compact operators, with Schauder's theorem on the adjoint.

Mathlib has compact operators as `IsCompactOperator`, and the subspace of them as `compactOperator` [@mathlib2026]. The ideal property is `IsCompactOperator.comp_clm`, and `isClosed_setOfPred_isCompactOperator` and `isCompactOperator_of_tendsto` give limits. For a compact operator on a Banach space, `IsCompactOperator.hasEigenvalue_or_mem_resolventSet` is part 1 of @thm:fred-spectrum, with `IsCompactOperator.hasEigenvalue_iff_mem_spectrum` and `IsCompactOperator.antilipschitz_of_not_hasEigenvalue`. Fredholm operators are `ContinuousLinearMap.IsFredholm`, with a complemented kernel in the definition. The index of a product is `ContinuousLinearMap.IsFredholm.index_comp`, and `ContinuousLinearMap.isOpen_setOfPred_isFredholm` and `ContinuousLinearMap.IsFredholm.eventually_nhds_index_eq` give @prop:fred-open.
