---
title: Notes
---

## History

Christiaan Huygens showed in his book on the pendulum clock that a body on a cycloid needs the same time from each height [@huygens1673]. He used geometry, before the calculus was published.

Niels Henrik Abel turned the question around. In 1823 he published papers in a new Norwegian journal of Christopher Hansteen. One of them has the first solution of an integral equation [@oconnor1998ab]. A short paper in German followed in 1826 in the first volume of Crelle's journal [@abel1826c]. It treats the kernel with every power between 0 and 1.

Johann Radon asked in 1917 how to find a function on the plane from its integrals over lines. The answer of @sec:abeq-radon is his, and an English translation of the paper appeared in 1986 [@radon1917].

In 1956 Allan Cormack, a lecturer of physics in Cape Town, worked at a hospital for a day and a half each week and saw how treatments with radiation were planned. The dose depends on how strongly the tissue on the way of the ray absorbs it. So he asked how to find the absorption inside the body by measurements from outside. He found nothing in the literature and solved the problem with Fourier series in the angle, as in @sec:abeq-support. His papers of 1963 and 1964 had almost no response [@cormack1963; @cormack1964]. Only in the 1970s he learned of Radon's work. He tells this in the lecture that he gave when he received the Nobel Prize for medicine in 1979 [@cormack1979]. Godfrey Hounsfield, who built the first scanner, received the prize with him.

Sigurdur Helgason proved the support theorem for functions that decrease faster than every power, in a space of any dimension [@helgason1965]. He and Donald Ludwig described the range [@ludwig1966].

The size of the singular values of $J^\beta$ was studied much later. The exact limit in @sec:abeq-loss is proved in [@dostanic1993] for $\beta \le \frac12$ and in [@vugorenflo1995] for all orders. Sharp bounds with an error term are in [@burman2007].

## Where it goes

The kernel $(t - s)^{-\alpha}$ is on one side of the diagonal only. Chapter 7 treats kernels with a stronger singularity on both sides, for which the integral exists only as a principal value. Chapter 12 looks at numerical methods. There the kernel of Abel appears again, with methods that are more exact than the one of @alg:abeq-invert.

For data with errors one does not use the formulas of this chapter as they stand. One damps the high frequencies, as in C6, or one uses the methods of @sec:hske-tikhonov.

## Other books

[@gorenflovessella1991] is a book on Abel's equation only, with many applications and with the theory of its stability. [@kress2014] treats weakly singular equations as a part of the general theory. [@natterer2001] is the standard book on the mathematics of tomography. It has Radon's formula, Cormack's formula and the range theorem in all dimensions, and also sampling and the algorithms.

In Mathlib [@mathlib2026], the integral behind Abel's inversion is `Complex.betaIntegral`. The formula with $\Gamma$ is `Complex.Gamma_mul_Gamma_eq_betaIntegral`, and Euler's reflection formula is `Complex.Gamma_mul_Gamma_one_sub`, with `Real.Gamma_mul_Gamma_one_sub` for real numbers. The Hölder condition of @prop:abeq-smoothing is `HolderWith`. Mathlib has no integrals of fractional order, no Abel equation and no Radon transform.
