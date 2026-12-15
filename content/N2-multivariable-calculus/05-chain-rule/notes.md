---
title: Notes
---

## History

Euler's textbook of the differential calculus of 1755 treats functions of two or more variables and their differentials [@euler1755]. It contains the theorem on homogeneous functions that we call Euler's identity (@prop:euler-homogeneous). Euler and his successors used the chain rule for partial derivatives in the classical form of @eq:chain-classical, with differentials and without a notion of a linear map.

Carl Jacobi studied the determinant of the partial derivatives of $n$ functions of $n$ variables in 1841 [@jacobi1841]. He called it the functional determinant, and it is now the Jacobian determinant. The rule @eq:chain-det for compositions belongs to its theory.

The derivative as a linear map came later, with the work of Fréchet and others in the early twentieth century, and it gave the chain rule the short form of @thm:chain-rule-rn. Jean Dieudonné built his course of analysis on the mean value inequality (@thm:mean-value-inequality) and not on the mean value theorem. Only the inequality holds for maps with values in $\mathbb{R}^m$ or in a space of infinite dimension [@dieudonne1960]. Jacques Hadamard asked in 1906 when a map with an invertible Jacobian matrix at each point is a bijection [@hadamard1906]; @exr:chain-hadamard gives his answer.

## Where it goes

Chapter 6 applies the chain rule twice to get second derivatives along a segment, and with them Taylor's formula in several variables. Chapter 8 uses the mean value inequality in the proof of the inverse function theorem, and the rule for the Jacobian matrix of an inverse map from @sec:chain-matrices. The determinants of the polar and spherical maps, $r$ and $\rho^2 \sin\varphi$, return in Chapter 11 as the factors in the change of variables for multiple integrals. Polar, cylindrical and spherical coordinates are also the setting of the heat and wave equations on discs and balls in the volumes on differential equations.

## Other books

[@spivak1965, Chapter 2] proves the chain rule with the same remainder estimate in a few lines. [@rudin1976, Chapter 9] treats the chain rule and the mean value inequality for maps between spaces $\mathbb{R}^n$, with operator norms as here. [@munkres1991, Chapter 2] and [@hubbard2015, Chapter 1] give many worked examples of the chain rule in matrices.
