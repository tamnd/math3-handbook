---
title: Notes
---

## History

David Hilbert and Henri Poincaré studied equations with principal values at almost the same time. An earlier example in the thesis of Yulian Sokhotski of 1873 remained unnoticed [@eomsingular2026]. In special cases Poincaré and Hilbert also described the step from the equation to a Fredholm equation, which we did with a regularizer. Fritz Noether gave the step its general form, and he introduced the index [@noether1920f]. The three theorems on solvability have his name, and in part of the literature so do the operators with a finite index.

Noether, a brother of Emmy Noether, was a professor at Breslau and lost this position in 1933. He went to Tomsk in the Soviet Union, and he was arrested in 1937. He was shot in 1941. In 1988 the Supreme Court of the Soviet Union declared that the charges had been without grounds [@oconnor2016no].

At the beginning of the 1920s Torsten Carleman reduced some equations of this kind to boundary value problems for holomorphic functions. In 1922 he solved the equation with the kernel $\log|x - t|$ on an interval by a formula [@carleman1922]. In the 1940s mathematicians in the Soviet Union extended the theory, and the monograph of Nikoloz Muskhelishvili collected it for Hölder functions [@eomsingular2026; @muskhelishvili1977]. F. G. Tricomi wrote in 1951 about the operator $T$ on an interval [@tricomi1951].

H. Glauert's textbook on the theory of thin wings appeared in 1926 [@glauert1983]. Finite parts come from Jacques Hadamard's lectures on partial differential equations [@hadamard1923]. For cracks, I. N. Sneddon computed in 1946 the stress near a crack that is opened by a constant pressure [@sneddon1946]. G. T. Symm solved potential problems in 1963 with a logarithmic kernel on a digital computer [@symm1963].

## Where it goes

Chapter 8 finds the solutions of $a\varphi + bS\varphi = f$ for functions $a$ and $b$ by a formula (@thm:rhpr-dominant). The number $\dim \ker A - \dim \ker A^{\mathsf T}$ is then the winding number of $\frac{a - b}{a + b}$. In @thm:siec-fredholm we know only that it is finite. Chapter 11 finds it again in a new way, from the index of Toeplitz operators, and extends it to systems of equations.

Chapter 9 treats equations on the half-line, which has one end. There too the behavior at the end decides how many solutions there are.

Chapter 12 solves Symm's equation on closed curves by a program with the splitting of the logarithm that the proof of @thm:siec-symm-curve uses.

In mechanics the same operators appear for the contact of two elastic bodies [@johnson1985]. The logarithmic and the hypersingular equation also describe waves that meet a thin screen [@stephanwendland1984]. The finite Hilbert transform appears in X-ray tomography, when the scanner sees only a part of the body [@noo2004].

## Other books

[@muskhelishvili1977] has the theory for Hölder functions on closed curves and on arcs. [@kress2014] gives a short account of the equations on closed curves with compact operators and the index. [@glauert1983] explains the theory of wings with little mathematics. For the commutators and the spaces BMO and VMO see N13.

In Mathlib [@mathlib2026], `ContinuousLinearMap.IsFredholm` is the property of @thm:siec-fredholm. The Chebyshev polynomials are `Polynomial.Chebyshev.T` and `Polynomial.Chebyshev.U`, and `Polynomial.Chebyshev.T_real_cos` is the formula $T_n(\cos\theta) = \cos n\theta$. Mathlib has no principal values on an interval, no finite part integrals and no operator $S$.
