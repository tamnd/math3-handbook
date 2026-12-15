---
title: Continued fractions
---

Cut a rectangle of 67 by 29 into squares, each as large as it can be. Two squares of side 29 fit, then three of side 9 in the strip that is left, then four of side 2, then two of side 1, as in @fig:cfr-opening. The counts 2, 3, 4, 2 are the quotients of Euclid's algorithm on 67 and 29, and they give
$$
\frac{67}{29} = 2 + \cfrac{1}{3 + \cfrac{1}{4 + \cfrac{1}{2}}} .
$$

::: figure fig:cfr-opening {fig=t1-cfr-opening width=0.95}
A rectangle of 67 by 29 cut into squares the greedy way: 2 squares of side 29, 3 of side 9, 4 of side 2 and 2 of side 1. The counts are the partial quotients of $67/29 = [2; 3, 4, 2]$.
:::

This chapter studies such expansions. For a rational number they are Euclid's algorithm in a new form. For an irrational number $x$ they never stop, and the fractions they produce are the best approximations to $x$: they give $22/7$ and $355/113$ for $\pi$, and the leap years of the calendar. The expansion is periodic exactly for the roots of quadratic equations, such as $\sqrt 2 = [1; 2, 2, 2, \dots]$. Chapter 8 uses the periods of $\sqrt d$ to solve Pell's equation $x^2 - d y^2 = 1$.

## Goals

After this chapter you can:

- expand a rational number and a square root as a continued fraction, with integer arithmetic only;
- compute the convergents $p_n/q_n$ by their recurrence, and use them to solve $ax - by = 1$;
- bound the error $|x - p_n/q_n|$, and decide with Legendre's criterion whether a fraction is a convergent;
- find the best fraction with a bounded denominator, as for $\pi$ and the calendar;
- prove that periodic expansions are exactly the expansions of quadratic irrationals.

## Prerequisites

From F1 you need [[euclidean-algorithm|Euclid's algorithm]] (@alg:euclid), [[bezout-identity|Bézout's identity]], [[irrational-number|irrational numbers]] (@def:pf-rational), [[fibonacci-number|Fibonacci numbers]] and the [[pigeonhole-principle|pigeonhole principle]] (@cor:card-pigeonhole). @sec:cfr-infinite uses the limit of a sequence in the sense of school calculus, and @sec:cfr-periodic uses the conjugate $a - b\sqrt d$ of $a + b \sqrt d$.
