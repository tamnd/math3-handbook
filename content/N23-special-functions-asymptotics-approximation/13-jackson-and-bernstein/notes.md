---
title: Notes
---

## History

In 1912 Bernstein gave the short proof of Weierstrass's theorem with the polynomials $B_n f$ and an argument from probability [@bernstein1912]. In the same year Jackson published his bounds for approximation by trigonometric sums and by polynomials [@jackson1912]. Bernstein's long paper on $|x|$ appeared in 1914 [@bernstein1914b]. It has the proof that $n E_n(|x|)$ has a limit.

Marcel Riesz found his formula for the derivative in 1914 and drew several inequalities for polynomials from it [@rieszm1914]. The paper of V. A. Markov on higher derivatives is best known in a German translation of 1916 [@markoff1916]. The class for the exponent 1 has its name from Zygmund, who studied it in a paper on smooth functions in 1945 [@zygmund1945].

Varga and Carpenter settled the question about $\frac{1}{2\sqrt\pi}$ in 1985 with proved bounds from both sides [@vargacarpenter1985]. The computed numbers $n E_n(|x|)$ do not prove such a thing by themselves. They grow so slowly that at $n = 104$ they are still below $0.28016$.

## Where it goes

Three positive kernels appear in this chapter: the Bernstein polynomials, the kernel of Fejér and the kernel of Jackson. In each case the mean of $|t|$ or $t^2$ with the kernel gives the rate, as for the kernels in Chapter 10.

The method of blocks goes much further than this chapter. Sums of pieces with frequencies near $2^k$ describe many spaces of smooth functions, and N13 builds its theory of Littlewood and Paley on them. If one measures the errors in $L^p$ and adds them up with weights, one gets the Besov spaces. The rate for rational functions belongs to N39. There $|x|$ is no longer a slow function, as @thm:chba-newman shows.

Splines, that is, functions made of polynomial pieces, have direct and inverse theorems too. The number of pieces takes the place of the degree. This is the basis of numerical methods with finite elements.

## Other books

DeVore and Lorentz [@devorelorentz1993] is the standard account of this chapter. It has the best constants, the theorem of Timan, saturation and splines. Cheney [@cheney1966] proves the theorems of Jackson in the style of a course. For holomorphic functions and for rates one can see in a computer, read Trefethen [@trefethen2019, Chapters 7 and 8].

Mathlib [@mathlib2026] has the uniform convergence of the Bernstein polynomials (`bernsteinApproximation_uniform`), the theorem of Weierstrass (`exists_polynomial_near_of_continuousOn`) and bounds for the derivatives of a polynomial at points outside $(-1, 1)$ (`Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one`). We found no modulus of continuity, no rate of approximation and no inverse theorem.
