---
title: Gröbner bases and Buchberger's algorithm
---

Let $I$ be an ideal of $k[x_1, \dots, x_n]$, given by generators. Does a polynomial $f$ lie in $I$? In one variable, division with remainder answers the question: for $g \ne 0$, $f$ lies in $(g)$ exactly when $g$ leaves the remainder $0$. In several variables we can divide by several polynomials, one after the other. But the remainder then depends on the order in which we use them. @fig:grob-opening divides $x^2y + xy^2 + y^2$ by $xy - 1$ and $y^2 - 1$ in both orders, and the remainders $x + y + 1$ and $2x + 1$ differ.

::: figure fig:grob-opening {fig=a7-grob-opening width=0.95}
Two divisions of $x^2y + xy^2 + y^2$. Left, each step uses $xy - 1$ if it can, and else $y^2 - 1$. Right, each step uses $y^2 - 1$ first. Each arrow names the multiple that is subtracted. The last line is the remainder.
:::

A Gröbner basis of $I$ is a finite set of generators for which the remainder depends only on $f$ and $I$. Then $f$ lies in $I$ exactly when the remainder is $0$. Every ideal has such a set, and Buchberger's algorithm finds it from any finite list of generators. Once we have it, we can test membership, eliminate variables, intersect ideals and compute Hilbert functions, all by exact computation.

## Goals

After this chapter you can:

- compare monomials in the lexicographic, the graded lexicographic and the graded reverse lexicographic order, and find leading terms;
- divide a polynomial by a list of polynomials in several variables;
- prove that every ideal has a Gröbner basis, and use one to decide membership;
- state and prove Buchberger's criterion, and run his algorithm by hand and by a program;
- compute the reduced Gröbner basis, which is unique, and so decide whether two ideals are equal;
- eliminate variables, and find equations for a curve given by polynomials in a parameter;
- compute Hilbert functions, radical membership and intersections of ideals.

## Prerequisites

From A4, Chapter 11, you need [[monomial-ideal|monomial ideals]], Dickson's lemma and the fact that $k[x_1, \dots, x_n]$ is Noetherian. From this book you need the trick of Rabinowitsch and certificates (Chapter 6) and the [[hilbert-function|Hilbert function]] (Chapter 9).
