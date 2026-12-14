---
title: Every polynomial has a root
---

The real graph of $y = x^3 - x + 1$ crosses the $x$-axis once, so the equation $x^3 - x + 1 = 0$ has one real solution. Over the complex numbers it has three (@fig:fta-opening). This chapter shows that the count is not an accident: a polynomial of degree $n$ has $n$ complex roots, if we count them with care.

::: figure fig:fta-opening {fig=s23-fta-opening width=0.95}
(a) The graph of $y = x^3 - x + 1$ meets the $x$-axis at one point, near $-1.32$. (b) In the complex plane the polynomial has three roots: the real one and two conjugate roots near $0.66 \pm 0.56\,i$.
:::

Chapter 10 solved $z^n = w$ and found $n$ solutions. The fundamental theorem of algebra says that every polynomial equation with complex coefficients has a solution in $\mathbb{C}$. So the complex numbers are the last numbers we need for polynomial equations. With the factor theorem, the polynomial then splits into $n$ factors of degree $1$, and the coefficients become sums and products of the roots.

## Goals

After this chapter you can:

1. use the factor theorem to find factors of a polynomial from its roots, and the roots from its factors;
2. state the fundamental theorem of algebra, and write a polynomial as a product of factors of degree $1$;
3. use conjugate roots to factor a polynomial with real coefficients into real factors of degree $1$ and $2$;
4. explain with winding numbers why every polynomial has a root, and say which steps of the proof need later volumes;
5. use Vieta's formulas to compute sums and products of roots without finding the roots.

## What you need

You need Chapters 6 to 10: the arithmetic of complex numbers, the [[complex-conjugate|conjugate]], the [[modulus]] and the triangle inequality $|u + v| \le |u| + |v|$, the [[argument]], the [[polar-form]], [[de-moivre-formula|De Moivre's formula]], and the $n$-th roots of Chapter 10. From earlier volumes you need polynomials with real coefficients, the quadratic formula, and the sum and the product of the roots of a quadratic equation.

::: note {for=teachers}
Section 1 proves the factor theorem over $\mathbb{C}$ with one identity, so that no long division is needed. Section 2 states the fundamental theorem and draws its consequences. Section 3 gives the winding argument with two honest gaps, which @rem:fta-gaps names. Do not skip it: the pictures of @fig:fta-winding are the reason to believe the theorem. Section 4 extends the sum and the product of the roots to all degrees. A common error is the sign of a factor (@pit:fta-factor-sign). Another one is to use conjugate roots for a polynomial whose coefficients are not real (@pit:fta-real-coefficients).
:::
