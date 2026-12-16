---
title: Notes
---

## History

Leonhard Euler found the sum $\sum \frac{1}{n^2} = \frac{\pi^2}{6}$ in a paper printed in 1740 [@euler1740b]. He compared the roots of $\sin x$ with the roots of a polynomial and multiplied the factors $1 - \frac{x^2}{n^2 \pi^2}$ without a proof that the product converges. @prop:res-basel gives the same value from the residues of $\frac{\pi \cot \pi z}{z^2}$, and Chapter 11 proves the product of the sine.

Augustin-Louis Cauchy introduced the word residue and the calculus of residues in the first volume of his Exercices de mathématiques of 1826 [@cauchy1826]. He used it to compute real integrals and sums of series, and to split rational functions into partial fractions. His residue was the coefficient of $\frac{1}{\varepsilon}$ in the expansion of $f(a + \varepsilon)$, which is @def:res-residue.

Camille Jordan proved the estimate @thm:res-jordan-lemma in the second edition of his Cours d'analyse [@jordan1894], and the lemma has his name since then. The book of Dragoslav Mitrinović and Jovan Kečkić [@mitrinovic1984] collects the methods of this chapter and many more, with the history of each and a large list of integrals and sums computed by residues.

## Where it goes

Chapter 7 applies the residue theorem to the logarithmic derivative $\frac{f'}{f}$, and gets the argument principle and Rouché's theorem. Chapter 11 writes $\pi \cot \pi z$ as a sum of partial fractions. Chapter 12 uses the keyhole integral of @prop:res-keyhole for the reflection formula of the Gamma function, and the sums of @sec:res-sums for values of the zeta function. The Fourier integrals of @sec:res-fourier come back in N8, where the Fourier transform is studied in general. In P1 the integral of @ex:res-cauchy-fourier is the characteristic function of the Cauchy distribution.

## Other books

[@ahlfors1979, Chapter 4] proves the residue theorem for cycles and computes the same classes of integrals, with the keyhole for powers and logarithms. [@steinshakarchi2003, Chapter 3] proves the theorem with toy contours, computes $\frac{\pi}{\sin \pi a}$ by a rectangle, and derives the reflection formula of the Gamma function from it. [@needham2023] explains residues with pictures of the vector field of $\bar f$. In Mathlib, @prop:cint-circle-powers for $n = -1$ is `circleIntegral.integral_sub_inv_of_mem_ball`, the Gaussian integral and its Fourier transform are `integral_gaussian` and `fourierIntegral_gaussian`, the Basel sum is `hasSum_zeta_two` and `riemannZeta_two`, and the partial fractions of $\pi \cot \pi z$ are `cot_series_rep` [@mathlib2026]. The residue theorem itself is not in Mathlib in the form of @thm:res-residue-theorem.
