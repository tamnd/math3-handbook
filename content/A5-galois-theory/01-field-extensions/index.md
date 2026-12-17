---
title: Field extensions and degree
---

Mark the pairs of integers $(a, b)$ with $\lvert a \rvert, \lvert b \rvert \le 3$, and send each one to the real number $a + b\sqrt 2$ (@fig:fext-opening). The grid of pairs is two-dimensional, but the numbers lie on one line, and no two pairs land on the same number. The numbers $a + b\sqrt 2$ with rational $a$ and $b$ form a field. It sits inside $\mathbb{R}$, yet it is a plane over $\mathbb{Q}$, with the basis $1$ and $\sqrt 2$. Its dimension, 2, is the first measure of how far $\sqrt 2$ is from the rationals.

::: figure fig:fext-opening {fig=a5-fext-opening width=0.95}
Left: the pairs $(a, b)$ with $\lvert a \rvert, \lvert b \rvert \le 3$ as points of a grid. Right: the same pairs sent to $a + b\sqrt 2$ on the real line, with three of them marked in both panels. No two pairs give the same number, because $\sqrt 2$ is irrational. So the field $\mathbb{Q}(\sqrt 2)$ is a line of real numbers and also a plane over $\mathbb{Q}$.
:::

Galois theory studies the fields that sit between two fields, and the symmetries that fix the smaller one. Before the symmetries, we need the fields themselves and a way to measure them. This chapter starts with four fields in which you can compute by hand: $\mathbb{Q}(\sqrt 2, \sqrt 3)$, $\mathbb{Q}(\sqrt[3]{2})$, the fields $\mathbb{Q}(i)$ and $\mathbb{Q}(\omega)$ of roots of unity, and the field $\mathbb{F}_4$ with four elements. Then it makes their common shape precise. A field extension $L/K$ is a field $L$ that contains $K$, and its degree $[L : K]$ is the dimension of $L$ as a vector space over $K$. An element of $L$ is algebraic when it is a root of a polynomial over $K$, and then the field $K(\alpha)$ that it generates is $K[x]/(m)$ for its minimal polynomial $m$. The tower law multiplies degrees, and with it we can show that $\sqrt 2 + \sqrt[3]{3}$ has degree 6 without computing its minimal polynomial. A short Go package computes in these fields with exact rationals: products, inverses, norms, traces and minimal polynomials. Every later chapter uses it.

## Goals

After this chapter you can:

- compute sums, products and inverses in fields such as $\mathbb{Q}(\sqrt 2, \sqrt 3)$ and $\mathbb{Q}(\sqrt[3]{2})$, by hand and with the extended Euclidean algorithm;
- find the minimal polynomial and the degree of an algebraic element, and prove that a polynomial is the minimal polynomial;
- compute degrees with the tower law, and draw the lattice of intermediate fields of a small extension;
- compute the norm and the trace of an element as the determinant and the trace of a matrix;
- prove that sums, products and inverses of algebraic elements are algebraic.

## Prerequisites

From A2 you need [[field|fields]] and their [[characteristic|characteristic]] (Chapter 1), the [[extension-degree|degree of a field extension]] and the tower law (Section 1.7), the [[minimal-polynomial|minimal polynomial]] of an operator and [[irreducible-polynomial|irreducible polynomials]] (Chapter 5), and the [[companion-matrix|companion matrix]] (Chapter 7). From A1 you need [[determinant|determinants]] and the [[trace|trace]] of a matrix. From A4 you need the [[polynomial-ring|polynomial ring]] $K[x]$, the field $K[x]/(f)$ of an [[adjoined-root|adjoined root]] (Chapter 2), the [[ring-norm|norm]] on $\mathbb{Z}[\sqrt d]$ (Chapter 3) and the [[eisenstein-criterion|Eisenstein criterion]] (Chapter 6). From F1 you need the [[extended-euclidean-algorithm|extended Euclidean algorithm]]. From the school volumes you need [[algebraic-number|algebraic numbers]].
