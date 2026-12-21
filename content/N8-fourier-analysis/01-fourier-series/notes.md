---
title: Notes
---

## History

Leonhard Euler's Introductio of 1748 treated the sine and the cosine as functions of a real variable and wrote them with the exponential, as $e^{i v} = \cos v + i \sin v$ [@euler1748]. This chapter uses that formula on every page.

In 1807 Joseph Fourier claimed in a memoir to the Paris Academy that an arbitrary function on an interval is a sum of sines and cosines. His book of 1822 solves the heat equation in a ring, a sphere and a cube with such series, and it finds the coefficients by integrals [@fourier1822]. Fourier gave no general proof that the series converges. @exr:fser-heat-ring follows his first series.

Peter Gustav Lejeune Dirichlet gave the first correct proof of convergence in 1829 [@dirichlet1829]. His functions are piecewise monotone with finitely many jumps, and at a jump the series converges to the mean of the two one-sided limits. Chapter 2 proves his theorem with the kernel that now carries his name.

Bernhard Riemann wrote his Habilitationsschrift on trigonometric series in 1854, and Richard Dedekind published it in 1867, after Riemann's death [@riemann1867]. To study the functions that such a series can represent, Riemann defined his integral by sums over partitions. He also proved that the coefficients of an integrable function tend to $0$, by the argument of @exr:fser-riemann-lemma.

Georg Cantor proved in 1872 that a trigonometric series that converges to $0$ at every point outside a set of a certain kind has all its coefficients $0$ [@cantor1872]. To describe the exceptional sets he defined the limit points of a set and the derived set. Cantor's theorem is about arbitrary trigonometric series, not only Fourier series, so it is a different statement from @thm:fser-uniqueness.

Henri Lebesgue's lectures of 1906 rebuilt the theory with his integral [@lebesgue1906]. They prove that the coefficients of every integrable function tend to $0$, the form of @thm:fser-riemann-lebesgue in this chapter, and they treat functions of bounded variation.

## Where it goes

Chapter 2 writes the Dirichlet kernel of @sec:fser-convolution in closed form and asks when $S_N f(\theta)$ converges to $f(\theta)$. It proves the tests of Dini and of Dirichlet and Jordan, sums the series by the means of Fejér and Abel, and measures the overshoot of the square wave near its jump. Chapter 3 proves Parseval's identity again in the language of this chapter, defines the Sobolev spaces of the circle by the decay of the coefficients, and sums $\zeta(2k)$. Chapter 4 solves the heat equation on the circle, the problem of @exr:fser-heat-ring, and proves Weyl's equidistribution theorem.

On $\mathbb{R}^n$ the coefficient becomes the Fourier transform of Chapter 5. The Riemann-Lebesgue lemma, the product rule for convolution and the decay of smooth functions all hold there, and their proofs follow the ones in this chapter.

## Other books

[@steinshakarchi2003a, Chapters 2 and 3] treat Fourier series on the circle, convolution, good kernels and uniqueness, with the vibrating string and the heat equation as motivation. [@katznelson2004, Chapter I] works in $L^1(\mathbb{T})$ from the start, studies the decay of the coefficients, and proves that every even convex sequence that tends to $0$ is the sequence of coefficients of an integrable function. Compare @ex:fser-slow-decay, where the coefficients decay as slowly as we like. [@folland1999, Chapter 8] treats convolution and Fourier series on the torus in any dimension.

In Mathlib [@mathlib2026], the circle of length $T$ is `AddCircle T` with the measure `AddCircle.haarAddCircle` of mass $1$, the wave $e_n$ is `fourier n`, and the coefficient is `fourierCoeff`. For a function on an interval, `fourierCoeffOn_eq_integral` gives the integral of @def:fser-fourier-coefficient. @prop:fser-derivative is `fourierCoeffOn_of_hasDerivAt`, @thm:fser-absolute-convergence is `hasSum_fourier_series_of_summable`, and `span_fourier_closure_eq_top` gives the density behind @thm:fser-uniqueness. Mathlib has the Riemann-Lebesgue lemma on $\mathbb{R}$ (`Real.zero_at_infty_fourier`) and on $\mathbb{R}^n$ (`Real.zero_at_infty_vector_fourierIntegral`), but not the lemma on the circle or the product rule for the coefficients of a convolution.
