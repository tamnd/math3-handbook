---
title: The polynomial method and the cap set problem
---

A deck has 81 cards. Each card shows one of three shapes, in one of three colors, with one of three fillings, one, two or three times. All combinations occur once. Three cards form a line if in each of the four features they are all equal or all different. How many cards can lie on the table without a line among them?

@fig:capm-opening shows the cards as points and a choice of 20 cards without a line. With 21 cards there is always a line. With more features the exact answer is known only up to six features.

::: figure fig:capm-opening {fig=d7-capm-opening width=1}
The 81 points $(x_1, x_2, x_3, x_4)$ with coordinates $0, 1, 2$ modulo 3. The square is chosen by $x_1$ and $x_2$, and the place in the square by $x_3$ (to the right) and $x_4$ (upward). On each axis the order is $2, 0, 1$. The 20 large points are the solutions of $x_1^2 + x_2^2 + x_3^2 = x_4^2$ other than the origin. No three of them form a line.
:::

For $n$ features there are $3^n$ cards. For many years nobody could show that a set without a line has at most $2.99^n$ cards. In May 2016 two proofs came within days, both of them short, and both of them with polynomials. They use an idea that E. Croot, V. Lev and P. Pach had made public earlier in the same month. The bound is $2.7552^n$.

This chapter teaches this way to use polynomials. We translate a question on finite sets into a statement on a polynomial of low degree, and then we count its monomials. The method also gives short proofs of facts on hyperplanes, on graphs and on sunflowers.

## Goals

After this chapter you can:

- state the Combinatorial Nullstellensatz with its two conditions, and use it to show that a system of conditions has a solution;
- find a 3-regular subgraph in a graph with average degree above 4 and largest degree 5, by equations modulo 3;
- write a function of three variables as a sum of slices, and compute the slice rank of a diagonal function;
- prove that a set without a line in $\mathbb{F}_3^n$ has at most $2.7552^n$ points, and that a family of subsets of $[n]$ without a sunflower with three petals has at most $(1.89 + o(1))^n$ members;
- build large sets without a line from small ones, and say which rates are proved and which are only claimed;
- find the largest sets in dimensions 1, 2 and 3 with a program, and prove the value 9 by hand.

## Prerequisites

You need linear algebra over the [[field]] $\mathbb{F}_p$ of the whole numbers modulo a prime $p$ (@sec:other-fields): subspaces, dimension, and [[rank-of-matrix|rank]]. You also need polynomials in several variables. @sec:capm-sunflowers uses the definition of a [[sunflower]] (@def:kkc-sunflower) and closes a gap that @sec:sunf-cube left open. Nothing from Chapter 8 is needed, although both chapters turn combinatorics into linear algebra.

The letter $p$ is a prime, and $F$ is a field. The letter $n$ is the dimension of the space $\mathbb{F}_p^n$, or the size of the ground set $[n]$. The function $\log$ is the natural logarithm.
