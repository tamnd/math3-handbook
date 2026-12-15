---
title: Notes
---

## History

Brook Taylor published the series that carries his name in 1715, in his book *Methodus incrementorum directa et inversa*. He got it as a limit of a formula for finite differences, and he did not ask whether the series converges. Gregory, Newton, Leibniz, Johann Bernoulli and de Moivre had found forms of the series before him [@oconnor2000t]. In 1772 Lagrange called it the basic principle of the differential calculus.

Lagrange tried to found the whole calculus on power series, in his *Théorie des fonctions analytiques* of 1797, and he defined the derivatives of $f$ as the coefficients of its series [@oconnor1999l]. In this work he also gave the remainder of @thm:taylor-lagrange, with the mean value theorem as his tool [@hairer2008]. Cauchy gave the second form of the remainder in the 1820s. He also gave the function $\exp(-1/x^2)$ of @ex:tay-flat, and so showed that a function is not always the sum of its Taylor series [@hairer2008]. This ended the program of Lagrange.

The proof in @exr:tay-e-irrational that $e$ is irrational is usually attributed to Joseph Fourier. In his thesis of 1895, Émile Borel proved that each sequence of real numbers is the sequence of derivatives at a point of a smooth function [@borel1895]. This is @exr:tay-borel. The thesis, with Darboux as advisor, also contains the covering theorem now named after Heine and Borel [@oconnor2008b].

## Where it goes

Chapter 13 uses the remainder to bound the error of numerical methods: the trapezoid rule and Simpson's rule, and Newton's method. Chapter 15 studies the Taylor series as a power series, with its radius of convergence, and proves that power series are smooth inside the interval of convergence. Chapter 16 proves the facts about $\exp$, $\sin$ and $\cos$ that the examples of this chapter use, and gets their series from @ex:tay-exp-remainder. In several variables the second derivative test uses the matrix of second derivatives, and the bump functions of @exr:tay-bump are a basic tool of analysis on manifolds.

## Other books

Spivak [@spivak2008, Chapter 20] gives Taylor's theorem with the Lagrange, the Cauchy and the integral form of the remainder, the computation of $e$, and many exercises. Abbott [@abbott2015, Chapter 6] proves the Lagrange form with the generalized mean value theorem and discusses $\exp(-1/x^2)$ with power series. Rudin [@rudin1976, Chapter 5] proves Taylor's theorem with the Lagrange form in a few lines, as Theorem 5.15. Hairer and Wanner [@hairer2008] show how these results grew from the computations of Newton, Euler and Lagrange.
