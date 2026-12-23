---
title: Notes
---

## History

Hilbert proved the spectral theorem for bounded quadratic forms on $\ell^2$ in the fourth of his papers on integral equations [@hilbert1906]. Besides the eigenvalues he found a "continuous spectrum", which he described by integrals defined through limits of his own. F. Riesz, who had shown that the continuous linear functionals on $C[a, b]$ are Stieltjes integrals [@riesz1909], wrote these integrals as Stieltjes integrals [@birkhoffkreyszig1984], and the measures of @sec:spbd-borel are the modern form of them. Riesz also recast the theorem for operators rather than forms and built the spectral family $E(t)$ from monotone limits of polynomials in $A$, the route of @exr:spbd-riesz-monotone. His book with Sz.-Nagy gives it in final form [@riesznagy1955]. Herglotz characterized the positive definite sequences as the Fourier coefficients of positive measures on the circle [@herglotz1911]. This is the result behind the spectral measures of unitary operators in @sec:spbd-normal.

Von Neumann introduced the abstract Hilbert space and proved the spectral theorem for unbounded self-adjoint operators [@vonneumann1930]. He used the Cayley transform to reduce it to the unitary case, as in @exr:spbd-von-neumann, and his theorem contains the bounded normal case. Stone's book of 1932 gave the theory in the form of spectral families, with many examples [@stone1932]. The splitting of the spectrum into pure point, absolutely continuous and singular continuous parts by the Lebesgue decomposition is used throughout mathematical physics. There singular continuous spectrum, once thought exotic, turned out to occur for natural operators.

Lanczos introduced his process in 1950 to compute eigenvalues of large matrices [@lanczos1950]. Golub and Welsch showed in 1969 that the nodes and weights of a Gauss rule are the eigenvalues and the squared first components of the eigenvectors of a Jacobi matrix [@golub1969], which is @prop:spbd-gauss-quadrature.

## Where it goes

Chapter 4 extends the spectral theorem and the multiplication form to unbounded self-adjoint operators, through the Cayley transform or through the resolvent. Then $-\Delta$ on $\mathbb{R}^n$ and the Hamiltonians of quantum mechanics become multiplication operators. Chapter 5 studies the unitary groups $e^{-itA}$ given by the Borel calculus and proves Stone's theorem. The decomposition of @sec:spbd-types returns in scattering theory, where the absolutely continuous subspace carries the states that escape to infinity. The connection between Jacobi matrices, orthogonal polynomials and Gauss rules of @sec:spbd-computing is taken up in the computation volumes. C1, Chapter 6, computes Gauss rules for general weight functions, and C3, Chapter 10, reads the Lanczos process as Gauss quadrature.

## Other books

[@reedsimon1972, Chapter VII] proves the spectral theorem for bounded self-adjoint operators in the order of this chapter: continuous calculus, spectral measures, multiplication form, projection-valued measures, and the decomposition of the spectrum. [@schmudgen2012, Chapters 4 and 5] treats projection-valued measures in detail and proves the theorem for bounded and unbounded normal operators. [@teschl2014, Chapter 3] gives a short proof through the Borel transform of the spectral measure, aimed at Schrödinger operators. [@rudin1991, Chapter 12] proves the theorem for normal operators from the Gelfand theory of commutative C*-algebras, the route that @sec:spbd-normal takes through N7.

Mathlib has the continuous functional calculus `cfc` for elements of C*-algebras, including bounded operators `H →L[ℂ] H`, built on the star homomorphism `cfcHom`, with `cfc_comp` for composition, and `IsSelfAdjoint.mem_spectrum_eq_re` for real spectra. In finite dimensions `LinearMap.IsSymmetric.eigenvectorBasis` and `LinearMap.IsSymmetric.eigenvalues` diagonalize a symmetric map, and `LinearMap.IsSymmetric.orthogonalFamily_eigenspaces` says that its eigenspaces are orthogonal. Projection-valued measures and the Borel calculus are not yet in Mathlib [@mathlib2026].
