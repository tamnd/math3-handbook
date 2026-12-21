---
title: Notes
---

## History

Hilbert studied quadratic forms in infinitely many variables in 1906, in the fourth communication on integral equations [@hilbert1906]. He split their spectrum into a point spectrum and a continuous spectrum, the parts of Section 8.3 that the multiplication $M$ shows. Riesz studied the equations $x - K x = y$ for compact $K$, with the norm of an operator [@riesz1918].

Toeplitz defined the numerical range of a matrix in 1918 and proved that its boundary is convex [@toeplitz1918]. Hausdorff completed the proof that the numerical range is convex in 1919 [@hausdorff1919]. Von Neumann gave the axioms of an abstract Hilbert space in 1930, and built the spectral theory of self-adjoint operators on it, unbounded ones included [@vonneumann1930].

Gelfand proved in 1941 that the spectrum of each element of a complex normed ring is not empty, and that the spectral radius is the limit of $\lVert a^n \rVert^{1/n}$ [@gelfand1941]. Rickart gave an elementary proof in 1958 that the spectrum is not empty, with no complex function theory [@rickart1958]. Beurling described the invariant subspaces of the shift on the Hardy space in 1949 [@beurling1949].

## Where it goes

Chapter 9 shows that the spectrum of a compact operator is countable, with no limit point other than $0$, and that each of its points other than $0$ is an eigenvalue. Chapter 10 uses @thm:sptr-self-adjoint and @prop:sptr-numerical-norm to show that $\lVert T \rVert$ or $- \lVert T \rVert$ is an eigenvalue of a compact self-adjoint operator $T$, the first step of the spectral theorem. Chapter 11 repeats the proofs of Sections 8.4 and 8.5 in a Banach algebra, and the theory of Gelfand built on them proves Wiener's lemma on Fourier series.

## Other books

[@brezis2011, Chapter 6] treats the spectrum of a bounded operator, the spectrum of a self-adjoint operator between the least and the greatest value of its quadratic form, and the spectral theorem for compact self-adjoint operators.

Mathlib has the adjoint of a bounded operator between Hilbert spaces as `ContinuousLinearMap.adjoint` [@mathlib2026]. The spectrum of an element of an algebra is `spectrum`, with `resolventSet` and `resolvent`. It is compact by `spectrum.isCompact`, and it lies in the closed disc of radius $\lVert a \rVert$ by `spectrum.subset_closedBall_norm`. The derivative of the resolvent is `spectrum.hasDerivAt_resolvent_const_left`. In a complex Banach algebra the spectrum is not empty by `spectrum.nonempty`, proved by Liouville's theorem as in Section 8.7. The spectral radius is `spectralRadius`, and Gelfand's formula is `spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius`. For a self-adjoint element of a C*-algebra, such as a self-adjoint operator on a Hilbert space, `IsSelfAdjoint.mem_spectrum_eq_re` says that the points of the spectrum are real.
