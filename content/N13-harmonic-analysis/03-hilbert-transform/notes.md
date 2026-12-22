---
title: Notes
---

## History

The matrices $\frac{1}{i - j}$ and $\frac{1}{i + j}$ are named after Hilbert, who studied bounded forms in infinitely many variables [@hilbert1906]. Schur showed that $\pi$ is the best constant [@schur1911]. Kolmogorov proved the weak bound in 1925 by the analytic functions of @exr:hht-kolmogorov-proof [@kolmogorov1925]. M. Riesz published his theorem in 1928, for the conjugate function and for the line [@riesz1928]. His proof uses powers of analytic functions. The book of Titchmarsh has a full account of the theory on the line [@titchmarsh1937]. Cotlar's inequality is from 1955 [@cotlar1955], and the exact law for indicator functions is from Stein and Weiss [@steinweiss1959]. Pichorides found the best constants of the theorem of Riesz in 1972 [@pichorides1972].

Rademacher [@rademacher1922] and Menshov [@menshov1923] proved the theorem on orthogonal series. In 1923 Kolmogorov constructed an integrable function whose Fourier series diverges almost everywhere [@kolmogorov1923]. Carleson proved in 1966 that this cannot happen in $L^2$ [@carleson1966], and Hunt extended the result to $p > 1$ [@hunt1968]. Fefferman [@fefferman1973] and Lacey and Thiele [@laceythiele2000] gave new proofs.

## Where it goes

The division into a good and a bad part, the truncations and the inequality of Cotlar return in Chapter 4 for kernels in $\mathbb{R}^n$. Chapter 5 uses the bounds of $S_R$ to divide the frequencies into dyadic blocks. In Chapter 6 $H$ maps $L^\infty$ to the space of functions of bounded mean oscillation, which completes @cor:hht-exponential. In Chapter 9 weights replace Lebesgue measure.

## Other books

[@duoandikoetxea2001, Chapter 3] and [@grafakos2014, Section 5.1] treat the transform on the line. [@katznelson2004, Chapter III] treats the conjugate function on the circle, and [@titchmarsh1937, Chapter V] treats Hilbert transforms with the classical methods.

Mathlib has no Hilbert transform [@mathlib2026]. It has Fourier multipliers for tempered distributions, so the operator on $L^2$ can be defined there. The theorems of this chapter are not in it.
