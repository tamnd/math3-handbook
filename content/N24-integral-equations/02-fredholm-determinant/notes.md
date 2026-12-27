---
title: Notes
---

## History

Ivar Fredholm worked on the Dirichlet problem in Paris in 1899. He published a first report on his integral equations in 1900 and the full theory in 1903 [@fredholm1903]. There he introduced the series $D(\lambda)$ for a continuous kernel, and he proved that the equation has exactly one solution for each right side if and only if $D(\lambda) \ne 0$. He did not say how he found the series. It is similar to a series that Helge von Koch had used for infinite matrices some years earlier. We take this from the survey in [@bornemann2010]. Fredholm's estimates need the inequality for determinants that Jacques Hadamard published in 1893. In the same year Hadamard published his theorem on entire functions of finite order [@hadamard1893], the other tool of this chapter.

David Hilbert went on with this work in six papers from 1904 to 1910. The first one derives the series from the determinants of finite matrices, with the rectangle rule as in @sec:fdet-opening, and proves the convergence [@hilbert1904]. It also has the series with 0 on the diagonal. Torsten Carleman studied the product $\prod_j (1 - \lambda \mu_j) e^{\lambda \mu_j}$ for kernels in $L^2$ [@carleman1921], and so the function $\det_2$ is often named after both. In 1918 Carleman had also found a continuous kernel whose operator is not in the trace class.

Einar Hille and Jacob Tamarkin gave bounds for the eigenvalues of smooth kernels [@hilletamarkin1931], and Frank Smithies gave bounds for the singular values [@smithies1938]. For operators on a Hilbert space there are several definitions of $\det(I + T)$, which all give the same number. Barry Simon's paper uses the traces of the exterior powers of $T$ [@simon1977], and @sec:fdet-trace-class goes through $\det_2$. Folkmar Bornemann showed that the matrix determinants with the nodes of Gauss are also a good numerical method, with bounds for the error [@bornemann2010].

## Where it goes

Chapter 3 studies the size of the singular values and the eigenvalues of a kernel. It uses the alternative of @sec:fdet-alternative for positive kernels, and Chapter 5 uses it for the integral equations of potential theory. In both chapters the transposed kernel decides if there is a solution. Chapter 7 uses the same theorem for equations with a Cauchy kernel.

The rules of @sec:fdet-trace-class come back in Chapters 10 and 11. There the operator is a product of two Hankel operators or an operator on an interval that grows, and the determinant is a function of a parameter. Chapter 12 returns to @alg:fdet-matrix and finds the speed of its convergence.

## Other books

[@lax2002] treats Fredholm's theory as a part of functional analysis and also has the trace class and Lidskii's theorem. [@kress2014, Chapters 2 to 4] has the theory of compact operators, of weakly singular kernels and of the alternative with a pair of spaces in place of $C(X)$ and $L^2(X)$. It does not need determinants. [@simon2005, Chapters 3 and 9] is the reference for $\det(I + T)$ and $\det_2$. [@bornemann2010] is easy to read after this chapter. It compares the definitions of the determinant and has short programs.

In Mathlib [@mathlib2026], a compact operator is `IsCompactOperator`, and a limit of compact operators is compact by `isCompactOperator_of_tendsto`. The alternative is `IsCompactOperator.hasEigenvalue_or_mem_resolventSet`, and `IsCompactOperator.hasEigenvalue_iff_mem_spectrum` says that a spectral value other than 0 is an eigenvalue. @lem:fdet-sylvester is `Matrix.det_one_sub_mul_comm`, with `Matrix.det_one_add_mul_comm` for the plus sign. The derivative of $\det(I + tA)$ at $t = 0$ is `Matrix.derivative_det_one_add_X_smul`, and the trace is the sum of the eigenvalues by `Matrix.trace_eq_sum_roots_charpoly`. For the size of a determinant there is `Matrix.det_le`, with the factor $n!$ and not with $n^{n/2}$. Mathlib has no Hadamard inequality for determinants, no Hilbert-Schmidt or trace class operators, no Fredholm determinant and no $\det_2$.
