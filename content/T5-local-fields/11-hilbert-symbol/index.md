---
title: Quadratic forms over $\mathbb{Q}_p$ and the Hilbert symbol
---

Does the equation $x^2 + y^2 = 3z^2$ have a solution in rational numbers, not all of them zero? If it has one, then it has one in $\mathbb{R}$ and in each field $\mathbb{Q}_p$. So we look at these fields first, and there the question is much easier. @fig:lqfm-opening shows the answer for four equations. For each equation only a few places are bad, and the number of bad places is even in each row.

::: figure fig:lqfm-opening {fig=t5-lqfm-opening width=0.95}
The equations $x^2 + y^2 = cz^2$ for $c = 5, 3, -1, -3$. On the left is the curve $x^2 + y^2 = c$ in the real plane, which is empty for $c < 0$. A filled box is a bad place: the equation has only the zero solution in this field. For the primes $p > 7$ none of the four equations is bad.
:::

This chapter answers the question over a local field for every quadratic form in any number of variables. The main tool is a symbol $(a, b)$ with the values $1$ and $-1$. Hilbert introduced it, and it says if $z^2 = ax^2 + by^2$ has a solution other than zero. The theorem of Chapter 7 on the norm index makes this symbol multiplicative in both entries. So we can compute with it, and a short formula gives its value over $\mathbb{Q}_p$.

A product of such symbols is a second invariant of a quadratic form, next to the discriminant. The rank, the discriminant and this invariant of Hasse decide everything: if the form has a zero, which numbers it represents, and to which other forms it is equivalent. From five variables on there is always a zero. Chapter 12 puts the fields $\mathbb{Q}_p$ together and gives the answer over $\mathbb{Q}$.

## Goals

After this chapter you can:

- split a quadratic form over a field into hyperbolic parts and a part with no zero;
- classify the quadratic forms over a finite field of odd order;
- compute the Hilbert symbol of two numbers in $\mathbb{Q}_p$ by hand;
- decide if a quadratic form over $\mathbb{Q}_p$ has a zero, and find one to a given precision;
- decide if two quadratic forms over $\mathbb{Q}_p$ are equivalent, and count the classes;
- describe the only quaternion algebra over a local field that is a division algebra.

## Prerequisites

From A2 you need quadratic forms over a field and their diagonal form (@def:form-quadratic-field, @thm:form-orthogonal-basis). From Chapter 3 you need Newton's method (@prop:lhen-newton), and from Chapter 4 the square classes (@cor:lcdv-square-classes, @ex:lcdv-square-classes-two). Section 4 uses the norms from an unramified extension and the norm index in prime degree (@prop:lunr-norm-units, @thm:lrmg-norm-index). If you read only about $\mathbb{Q}_p$, you can replace both by the direct proof in @sec:lqfm-formulas. Section 8 uses the quaternion algebras of A6 (@def:csa-quaternion-algebra, @prop:csa-quaternion-simple).

A *local field* is nonarchimedean, as in @def:lcmp-local-field. For a local field $K$ the letters $\pi$, $k$, $q$, $\mathcal{O}_K$, $U_K$ and $v_K$ are a uniformizer, the residue field, its number of elements, the valuation ring, the group of units and the valuation. In the whole chapter the characteristic of the fields is not $2$. The residue characteristic may be $2$, as for $\mathbb{Q}_2$. We say so where a statement needs an odd $q$.
