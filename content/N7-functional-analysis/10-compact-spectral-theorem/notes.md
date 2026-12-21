---
title: Notes
---

## History

Hilbert began the theory in 1904, in the first of his communications on integral equations [@hilbert1904]. He treated an equation with a continuous symmetric kernel as a limit of linear systems, and expanded functions in the eigenfunctions. Schmidt proved the results in 1907 with no limit of matrices [@schmidt1907]. In the same paper he expanded a kernel that is not symmetric in pairs of functions, the form @eq:cst-schmidt, and found its best approximation by sums of $N$ products, as in @exr:cst-schmidt-best.

Mercer proved in 1909 that a continuous kernel of positive type is the uniform sum of its eigenfunction series [@mercer1909]. Weyl found in 1912 the law @eq:cst-weyl for the number of eigenvalues of a membrane [@weyl1912]. The same paper proved the inequalities for the eigenvalues of a sum that part 3 of @exr:cst-schmidt-best uses. Fischer had found the min-max form of the eigenvalues of a quadratic form in 1905 [@fischer1905]. Courant made it a method for differential operators in 1920 [@courant1920]. The book of Riesz and Szőkefalvi-Nagy proves the theorems of this chapter for abstract compact operators, in the order of Section 10.2 [@riesznagy1955].

## Where it goes

Chapter 11 defines functions of a normal element of a C*-algebra, and so extends @eq:cst-function from the eigenvalues of a compact operator to the whole spectrum. N12 proves the spectral theorem for self-adjoint operators that are not compact, and for unbounded ones such as $-d^2/dx^2$, with an integral over the spectrum in place of the sum. The singular values lead to the Schatten classes, in which the Hilbert-Schmidt and the trace class operators are the cases of the exponents $2$ and $1$. Mercer kernels return as reproducing kernels in statistics and machine learning, and the expansion of @prop:cst-min-kernel is the Karhunen-Loève expansion of Brownian motion.

## Other books

[@lax2002, Chapters 28 to 30] proves the spectral theorem for compact symmetric operators, gives examples from integral and differential operators, and treats the singular values, the trace class and the Hilbert-Schmidt class. [@brezis2011, Chapter 6] proves the theorem with the spectral theory of compact operators, and Chapter 8 applies it to Sturm-Liouville problems.

Mathlib has the theorem for a compact symmetric operator on a complex or real Hilbert space [@mathlib2026]. `ContinuousLinearMap.orthogonalComplement_iSup_eigenspaces_eq_bot` says that the eigenspaces span a dense subspace, which is part 3 of @thm:cst-spectral. `ContinuousLinearMap.finite_dimensional_eigenspace` says that each eigenspace of an eigenvalue $\mu \ne 0$ has finite dimension. `IsSelfAdjoint.hasEigenvector_of_isMaxOn` says that a maximum of the Rayleigh quotient `ContinuousLinearMap.rayleighQuotient` on a sphere is an eigenvector, which is the end of Step 1. In finite dimension, `LinearMap.IsSymmetric.eigenvectorBasis` gives the orthonormal basis of eigenvectors. The min-max principle, the Hilbert-Schmidt operators, the trace class and Mercer's theorem are not yet in Mathlib.
