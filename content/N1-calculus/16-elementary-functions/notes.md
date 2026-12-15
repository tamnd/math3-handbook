---
title: Notes
---

## History

The series of the sine, the cosine and the arctangent were found first in Kerala, in the south of India, by Madhava, who lived from about 1350 to about 1425. With $x = 1$ in the series of the arctangent he had the series of @prop:leibniz-pi for $\pi/4$, more than two hundred years before Gregory and Leibniz found it again in Europe [@oconnor2000m]. Archimedes computed the polygons of @sec:elem-irrational up to 96 sides, by hand and with careful bounds on each square root, and stated $3\tfrac{10}{71} < \pi < 3\tfrac17$ in his *Measurement of a circle* [@heath1921].

Leonhard Euler put these functions at the center of analysis. His *Introduction to the analysis of the infinite* of 1748 treats the exponential function, the logarithm, the sine and the cosine as functions given by series, and no longer as lengths in a figure. Euler also fixed the letters $e$ and $\pi$ [@oconnor1998e]. The same book gives the formula $e^{ix} = \cos x + i \sin x$, which joins the series of $\exp$, $\sin$ and $\cos$ through complex numbers. This volume stays with real numbers, so the formula does not appear here. It explains why the series of $\sin$ and $\cos$ look like parts of the series of $\exp$, and why @sec:elem-hyperbolic finds the same identities with other signs.

Johann Heinrich Lambert proved in 1768 that $\pi$ is irrational. He expanded the tangent as a continued fraction and showed that $\tan x$ is irrational for each rational $x \ne 0$; since $\tan(\pi/4) = 1$, the number $\pi/4$ is not rational [@oconnor2004l]. The short proof of @thm:pi-irrational is due to Ivan Niven, who published it on one page in 1947 [@niven1947]. The proof that $e$ is irrational in @prop:e-irrational goes back to Euler and Fourier. Hermite proved in 1873 that $e$ is transcendental, and Lindemann in 1882 that $\pi$ is: neither is a root of a polynomial with integer coefficients.

## Where it goes

Chapter 17 meets $\exp$, $\sin$ and $\cos$ again as the solutions of the differential equations $y' = ky$ and $y'' = -y$, and @exr:elem-exp-unique is the first case of its theorem on uniqueness. The integral $\pi = 4\int_0^1 dt/(1 + t^2)$ is a test case for the numerical integration of later chapters, and Machin's formula (@alg:machin) computes $\pi$ to a thousand digits from the series of the arctangent. N2, Chapter 3 defines the length of a curve and proves that the arc of the unit circle from $(1, 0)$ to $(\cos t, \sin t)$ has length $t$, so that $\pi$ is half the length of the circle. The complex exponential, and with it $e^{ix} = \cos x + i \sin x$, comes in the volume on complex analysis, where $\exp$, $\sin$ and $\cos$ have the same series as here.

## Other books

Rudin [@rudin1976, Chapter 8] builds $\exp$, $\ln$, $\sin$ and $\cos$ from power series as this chapter does, but with complex numbers from the start, so that one series gives all of them. Spivak [@spivak2008, Chapters 15 to 20] goes the other way. He defines $\pi$ and the trigonometric functions through areas and integrals, $\ln$ as an integral, and $\exp$ as its inverse. He proves that $\pi$ and $e$ are irrational in Chapters 16 and 20. Hairer and Wanner [@hairer2008] follow the history, with the series of Euler and Madhava and many tables. Abbott [@abbott2015] treats power series with care and leaves many of these functions to the exercises.
