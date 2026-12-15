---
title: Diophantine equations
---

The triple $3, 4, 5$ satisfies $3^2 + 4^2 = 5^2$, and so do $5, 12, 13$ and $20, 21, 29$. Are there infinitely many such triples, and can we list them all? @fig:dio-opening plots every triple with no common factor and with $c \leq 300$. There are 47 of them, and they scatter over the quarter disc with no clear pattern. @sec:dio-pythagoras finds a formula that gives each of them once.

::: figure fig:dio-opening {fig=t1-dio-opening width=0.7}
The primitive solutions of $a^2 + b^2 = c^2$ with $c \leq 300$, each drawn as the two points $(a, b)$ and $(b, a)$. A solution with hypotenuse $c$ lies on the dashed circle of radius $c$ when $c$ is 100, 200 or 300, and between these circles otherwise.
:::

An equation to be solved in integers, or in rational numbers, is a Diophantine equation, after Diophantus of Alexandria. Unlike an equation over the real numbers, it has no general method of solution. Each equation needs its own idea: a factorization, a congruence, a bound, or an argument that a solution would give a smaller one. This chapter collects these ideas. It proves that $x^4 + y^4 = z^2$ has no solution in positive integers, finds all rational points on a circle, and ends with the long story of Fermat's last theorem.

## Goals

After this chapter you can:

- solve an equation by factoring, rule it out by a congruence, or reduce it to finitely many cases by a bound;
- write down all primitive Pythagorean triples, by factoring and by lines through a point of the unit circle;
- run an argument by infinite descent, and use it to prove that $x^4 + y^4 = z^2$ has no positive solution;
- find all rational points of a conic from one of them, and test $ax^2 + by^2 + cz^2 = 0$ with Legendre's conditions;
- solve $y^2 = x^3 - 2$ in $\mathbb{Z}[\sqrt{-2}]$ and rule out $y^2 = x^3 + 7$, and state Catalan's conjecture and Fermat's last theorem.

## Prerequisites

From F1 you need the [[greatest-common-divisor|greatest common divisor]], the solution of $ax + by = c$ (@prop:div-linear-solvable), [[congruence|congruences]] and the [[well-ordering-principle|well-ordering principle]]. From this volume you need the quadratic residues of Chapter 3, the supplementary law for $-1$ (@thm:qres-supplements), and the Gaussian integers of @sec:sqs-gaussian. Chapter 8 supplies Pell's equation for some exercises.
