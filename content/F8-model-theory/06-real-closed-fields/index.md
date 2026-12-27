---
title: Real closed fields and Tarski's theorem
---

How many real roots does $x^3 - 3x + 1$ have, and where are they? We can answer without a picture and without approximations. Write down four polynomials, put in a number, and count the changes of sign. @fig:rcfm-opening shows the count next to the graph.

::: figure fig:rcfm-opening {fig=f8-rcfm-opening width=0.9}
The graph of $p(x) = x^3 - 3x + 1$ on the interval $[-2.2, 2.2]$. Under each of the points $-2, 0, 1, 2$ stand the signs of the four polynomials of the Sturm chain of $p$, and the number of changes of sign. The number goes down by one at each root. The picture leaves out the part of the graph outside the interval, where there are no more roots.
:::

The method is due to Sturm. It uses only the operations of a field and the order. So it works in each ordered field in which polynomials have the intermediate value property. These fields are the *real closed fields*. They have a purely algebraic description, found by Artin and Schreier: $-1$ is not a sum of squares, and no larger algebraic extension has this property.

Tarski proved that the theory of real closed fields eliminates quantifiers in the language of ordered fields. Each statement about real numbers that uses $+$, $\cdot$, $<$ and quantifiers over the real numbers is then equivalent to a statement without quantifiers, and so it can be decided. Elementary geometry is part of this, since points are pairs of numbers.

Section 6.1 counts roots and finds a condition for a quartic to be never negative. Sections 6.2 and 6.3 treat orders and real closed fields, and Section 6.4 proves Sturm's theorem. Section 6.5 builds the real closure of an ordered field. Section 6.6 proves Tarski's theorem with the test of Chapter 4. Section 6.7 describes the definable sets, and Section 6.8 solves Hilbert's seventeenth problem. Section 6.9 gives a second proof, which is an algorithm.

## Goals

After this chapter you can:

1. decide if a field has an order, and find all orders of small fields;
2. prove that a field is real closed by one of four equivalent conditions;
3. count the different real roots of a polynomial in an interval with a Sturm chain, by hand and by a program;
4. build the real closure of an ordered field and prove that it is unique;
5. prove that the theory of real closed fields eliminates quantifiers, is complete and is decidable;
6. describe the definable subsets of the line and the growth of definable functions, and prove that some functions are not definable;
7. write a polynomial that is never negative as a sum of squares of rational functions, and explain why polynomials are not enough.

## Prerequisites

From Chapter 4 you need the test for elimination (@thm:qelm-test), completeness by one small structure (@prop:qelm-complete) and the way from elimination to decision (@rem:qelm-decision). From algebra you need the [[ordered-field|ordered field]] of N1 (@def:reals-ordered-field), fields of fractions (@thm:idom-fraction-field), primitive elements (@thm:sepn-primitive-element), the Galois correspondence (@thm:ftgt-fundamental), Sylow subgroups (@thm:syl-first) and algebraic closures (@thm:aclo-existence, @thm:aclo-uniqueness). Zorn's lemma (@thm:cho-zorn) gives orders and real closures. Chapter 5 is not needed, but it helps to compare.
