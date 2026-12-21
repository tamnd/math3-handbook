---
title: Notes
---

## History

Parseval read his memoir to the Paris Academy on 5 April 1799, and it was printed in 1806 [@parseval1806]. It states, without proof, an identity for the product of two series, of which @eq:ltwo-polarized is the form for Fourier series. Fischer and F. Riesz published the theorem of Section 3.3 in notes of 1907 in the Comptes rendus [@riesz1907a; @fischer1907]. Fischer introduced convergence in mean and proved that $L^2$ is complete. Riesz proved that each square summable sequence is the sequence of coefficients of a function, for any orthonormal system.

Bernstein proved @thm:ltwo-bernstein in a note of 1914 [@bernstein1914]. Herglotz's paper of 1911 represents the power series with positive real part in the disc by Stieltjes integrals, the form of @exr:ltwo-herglotz-harmonic [@herglotz1911]. Wiener proved his lemma in his long paper on Tauberian theorems [@wiener1932]. Gelfand gave the proof by the maximal ideals of a Banach algebra in 1941 [@gelfand1941].

## Where it goes

Chapter 4 proves Wirtinger's inequality and the isoperimetric inequality with Parseval's identity. Chapter 6 proves the analogue of Section 3.3 on $\mathbb{R}^n$, Plancherel's theorem. Chapter 8 defines $H^s(\mathbb{R}^n)$ with the same weights $(1 + |\xi|^2)^s$, and proves its embedding for $s > \frac{n}{2}$. Chapter 10 extends @thm:ltwo-herglotz to locally compact abelian groups as Bochner's theorem, and the probability volume P3 states it for characteristic functions.

## Other books

[@steinshakarchi2003a, Chapter 3] proves the mean square convergence and Parseval's identity at the level of Sections 3.1 to 3.3. [@katznelson2004, Chapter I] treats absolutely convergent series with Bernstein's theorem, and Fourier-Stieltjes coefficients with Herglotz's theorem. Its Chapter VIII proves Wiener's lemma with Banach algebras.

Mathlib has the orthonormal system $(e_n)$ in $L^2$ of `AddCircle T` as `orthonormal_fourier`, its density as `span_fourierLp_closure_eq_top`, and the Hilbert basis as `fourierBasis`, with coefficients `fourierBasis_repr` [@mathlib2026]. Parseval's identity is `tsum_sq_fourierCoeff` and `hasSum_sq_fourierCoeff`, and the convergence in $L^2$ is `hasSum_fourier_series_L2`. The measure there is `haarAddCircle`, of total mass $1$. Mathlib has the kernel of @exr:ltwo-herglotz-harmonic as `herglotzRieszKernel`, and Sobolev spaces on vector spaces through tempered distributions. It has neither $H^s(\mathbb{T})$ nor the theorems of Bernstein and Herglotz.
