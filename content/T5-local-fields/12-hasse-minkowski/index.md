---
title: The Hasse-Minkowski theorem
---

Does the equation $5x^2 + 7y^2 = 13z^2$ have a solution in whole numbers other than zero? A search finds $(3, 1, 2)$ after a few steps. But a search that finds nothing proves nothing. For $3x^2 + 5y^2 = 7z^2$ you could search for a year. There is a better way. We ask the question in $\mathbb{R}$ and in the fields $\mathbb{Q}_p$, where Chapter 11 answers it with a few signs. The theorem of this chapter says that the answers in these fields decide the question in $\mathbb{Q}$, for each quadratic equation of this kind and any number of variables.

::: figure fig:lhmk-opening {fig=t5-lhmk-opening width=0.73}
The curve $5X^2 + 7Y^2 = 13$ and its rational points $(x/z, y/z)$ with $z \leq 13$. The solution $(3, 1, 2)$ gives the point $(\frac32, \frac12)$ and its three mirror images. @sec:lhmk-opening shows how one point gives all the others.
:::

@fig:lhmk-opening shows how rare the small solutions are. The theorem is due to Minkowski for $\mathbb{Q}$ and to Hasse for all number fields. We prove it with three tools. The first is a formula of Hilbert: the product of the signs over all places is $1$. This is the reciprocity law of Gauss in a new form. The second is Dirichlet's theorem on primes in progressions. The third is weak approximation. With them we build a rational number that behaves in a given way at each place.

Then we use the theorem. It tells which numbers a form represents and when two forms are equivalent. It proves that a number is a sum of three squares if it does not have the form $4^a(8b + 7)$. At the end we look at the border. For equations of degree $4$ the principle fails, and we prove this for one equation. For quadratic forms over $\mathbb{Z}$ it fails too, in a way that we can describe.

## Goals

After this chapter you can:

- find all places where a conic has no point, and use that their number is even;
- decide if a quadratic form over $\mathbb{Q}$ has a rational zero, and find one for a conic;
- decide if a form represents a number, and if two forms are equivalent over $\mathbb{Q}$;
- turn a rational solution of $x^2 + y^2 + z^2 = n$ into a solution in whole numbers;
- prove that an equation has solutions at each place and none in $\mathbb{Q}$;
- explain the difference between equivalence over $\mathbb{Q}$, over all $\mathbb{Z}_p$ and over $\mathbb{Z}$.

## Prerequisites

From Chapter 11 you need the Hilbert symbol and its formulas (@def:lqfm-symbol, @thm:lqfm-formulas), the Hasse invariant (@def:lqfm-hasse), and the results on zeros and classes of forms (@thm:lqfm-isotropy, @thm:lqfm-classification). From Chapter 1 you need weak approximation (@thm:labs-weak-approximation). From T1 you need quadratic reciprocity (@thm:rcp-reciprocity), and from T2 the theorem on conics (@thm:padl-ternary) and Dirichlet's theorem (@thm:dzet-dirichlet).

In this chapter $v$ is a place of $\mathbb{Q}$. It is a prime $p$ or $v = \infty$, and $\mathbb{Q}_\infty = \mathbb{R}$. A *zero* of a form is a vector $x \neq 0$ with $Q(x) = 0$, and a form with a zero is isotropic. A form $Q$ over $\mathbb{Q}$ is also a form over each $\mathbb{Q}_v$. We write $d(Q)$ for its discriminant in $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ and $\varepsilon_v(Q)$ for the Hasse invariant over $\mathbb{Q}_v$. For $v = \infty$ it is the same product of symbols. For a form with $s$ negative entries this is $(-1)^{s(s - 1)/2}$, so it depends only on the form, by @thm:form-sylvester. The rule @eq:lqfm-hasse-sum holds for it too. By $\langle a_1, \dots, a_n \rangle$ we mean the form $a_1x_1^2 + \dots + a_nx_n^2$ with $a_i \neq 0$.
