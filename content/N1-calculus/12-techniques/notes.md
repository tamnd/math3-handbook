---
title: Notes
---

## History

Gottfried Wilhelm Leibniz and Johann Bernoulli wrote on the integration of rational functions in 1702 and 1703. They split the denominator into factors and the fraction into simple parts, as in @thm:partial-fractions. Leibniz doubted that $x^4 + a^4$ splits into real quadratic factors, and he took this as a sign that some rational functions need new transcendental functions. In fact $x^4 + a^4 = (x^2 + \sqrt 2 a x + a^2)(x^2 - \sqrt 2 a x + a^2)$. The question was settled once Euler and later Gauss proved that each real polynomial splits into real factors of degree 1 and 2.

John Wallis found his product in 1656 in *Arithmetica Infinitorum* [@wallis1656]. He knew the areas under $(1 - x^2)^n$ for integers $n$, which are our $W_{2n+1}$, and he wanted the area of the quarter disk, which is the case $n = \frac12$. He guessed the value by interpolation between the known cases, without a proof in our sense. His product is the first infinite product for $\pi$ that works with rational numbers only.

Leonhard Euler showed in a paper written in 1734 that $H_n - \ln n$ tends to a constant, and he computed it to five decimals [@euler1740]. He later used the comparison of a sum with an integral to compute many such constants. It is still not known whether $\gamma$ is rational. [@havil2003] tells the story of $\gamma$. Colin Maclaurin stated the integral test in his *Treatise of Fluxions* of 1742, and Augustin-Louis Cauchy gave it the form of @thm:integral-test.

Euler found the gamma function in two letters to Christian Goldbach of 1729 and 1730. He first wrote it as an infinite product and then as an integral, close to @eq:tech-gamma [@davis1959]. Adrien-Marie Legendre gave it the name and the letter $\Gamma$ in the early 19th century.

Abraham de Moivre studied the binomial coefficients for questions of chance. Around 1730 he found that $n!$ is close to $C \, n^{n + 1/2} e^{-n}$ for a constant $C$ that he computed as a number [@oconnor2004m]. James Stirling found in the same years, in his *Methodus Differentialis* of 1730, that $C = \sqrt{2\pi}$ [@stirling1730]. De Moivre then used the formula to approximate the binomial law by the curve $e^{-x^2/2}$. Pierre-Simon Laplace computed $\int e^{-x^2} \, dx = \sqrt \pi$ in a memoir of 1774 on probability [@laplace1986], and the normal law became a central object of probability.

## Where it goes

Chapter 13 computes integrals that have no antiderivative in closed form, such as $\int_0^1 e^{-x^2} \, dx$, with numerical rules and error bounds. The trapezoids of the proof of @thm:stirling return there as the trapezoid rule. Chapter 14 proves the differentiation under the integral sign for more general families, with uniform convergence. Chapter 15 gives the Taylor series that produce the asymptotic series for $H_n$ and for $\ln n!$, and the Euler and Maclaurin formula refines @thm:integral-test into an expansion. The volume on complex analysis computes integrals such as $\int_0^\infty \frac{\sin x}{x} \, dx = \frac\pi2$ with residues, and studies $\Gamma$ as a function of a complex variable. The volume on probability uses @thm:gaussian-integral for the normal law and Stirling's formula for the central limit theorem of the binomial law. The volume on measure and integration replaces most improper integrals with Lebesgue integrals and makes the limits of this chapter one case of a general theorem.

## Other books

[@spivak2008, Chapter 19] treats integration in elementary terms, with partial fractions, many substitutions and Wallis's product in the problems. [@abbott2015, Sections 8.3 and 8.4] build the gamma function and prove Stirling's formula in the style of this chapter. [@rudin1976, Chapter 8] proves the main properties of $\Gamma$ and Stirling's formula. [@hairer2008, Chapter II] follows Wallis, Euler and Stirling with their original computations. [@graham1994, Chapter 9] compares sums with integrals in the style of @sec:tech-integral-test and gives the asymptotic series of $H_n$ and $n!$. [@stillwell2010] puts Wallis's product and the work of Euler into their history.
