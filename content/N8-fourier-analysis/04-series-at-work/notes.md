---
title: Notes
---

## History

Fourier's book of 1822 solves the heat equation with trigonometric series, and the ring is one of its first examples [@fourier1822]. The decay of the coefficients by the factors $e^{-n^2 t}$ of Section 4.5 is his.

The isoperimetric property of the circle was known to the Greeks, but a proof that the circle is best, and not only that a best curve must be a circle, came in the nineteenth century. Hurwitz gave the proof of Section 4.3 in 1902, first for convex curves and then for all rectifiable closed curves [@hurwitz1902]. His paper also contains the inequality of Section 4.2. It carries the name of Wirtinger, whose proof Blaschke published in his book on the circle and the sphere in 1916.

Bohl, Sierpiński and Weyl proved independently in 1909 and 1910 that the multiples of an irrational number are uniformly distributed modulo $1$ [@bohl1909; @sierpinski1910]. Bohl met the problem in the perturbations of the planets. Weyl's paper of 1916 defined uniform distribution modulo $1$ in general, proved the criterion by exponential sums, and treated polynomials by the differencing of @exr:fwrk-weyl-differencing [@weyl1916]. Van der Corput's difference theorem of 1931 made the step from polynomials of degree $d$ to $d + 1$ a general principle [@kuipers1974, Chapter 1].

Newcomb noticed in 1881 that the first pages of the tables of logarithms were more worn than the last, and stated the law $\log_{10}(1 + \frac1d)$ [@newcomb1881]. Benford found it again in 1938 in twenty tables of data [@benford1938]. The powers of $2$ obey it exactly in the limit, by @cor:fwrk-benford.

Weierstrass presented his function to the Berlin Academy in 1872, and du Bois-Reymond published it in 1875 [@duboisreymond1875]. Hardy proved in 1916 that it has no finite derivative for every $b > 1$ with $ab \ge 1$ [@hardy1916]. The delayed means of Section 4.7 carry the name of de la Vallée Poussin, who used them in the theory of best approximation by trigonometric polynomials.

## Where it goes

Chapter 3 extends Wirtinger's inequality to every function with a derivative in $L^2(\mathbb{T})$. Chapter 7 proves the Poisson summation formula and from it the identity $\sum_n e^{-n^2 t} e^{in\theta} = \sqrt{\pi/t} \sum_k e^{-(\theta - 2\pi k)^2/4t}$, which shows $H_t > 0$ and explains the number $1.7726372$ of Section 4.6. The volume C12 studies the heat equation on general domains and manifolds, where the heat kernel on the circle is the simplest case.

N10 proves Weyl's theorem on the rotations of the circle again, by unique ergodicity, and there the uniform distribution of $n\alpha$ becomes a property of the map $x \mapsto x + \alpha$. The discrepancy of Section 4.8 measures the quality of point sets for numerical integration in quasi-Monte Carlo methods. G3 Chapter 2 proves the isoperimetric inequality for every rectifiable closed curve, by Erhard Schmidt's comparison with a circle.

## Other books

[@steinshakarchi2003a, Chapter 4] treats the same four applications at the level of this chapter: the isoperimetric inequality, Weyl's theorem, a continuous function with no derivative and the heat equation on the circle. [@korner1988, Part I] proves Weyl's equidistribution theorem in a short chapter with its history. [@kuipers1974, Chapters 1 and 2] is the reference on uniform distribution modulo $1$, with van der Corput's theorem, the discrepancy and the inequality of Erdős and Turán.

Mathlib has the coefficient of a derivative on an interval as `fourierCoeffOn_of_hasDerivAt`, used in @exr:fwrk-lean, and Parseval's identity on `AddCircle T` as `tsum_sq_fourierCoeff` [@mathlib2026]. The rotation by $a$ of the circle is ergodic exactly when $a$ has infinite order, `AddCircle.ergodic_add_left`. The heat kernel on the circle is the Jacobi theta function `jacobiTheta₂` at $z = \theta/2\pi$ and $\tau = it/\pi$. The Gaussian case of the Poisson summation formula is `Real.tsum_exp_neg_mul_int_sq`. Mathlib has neither Weyl's criterion nor Wirtinger's inequality nor the isoperimetric inequality.
