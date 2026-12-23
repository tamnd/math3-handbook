---
title: Extensions of local fields
---

How large is $\sqrt2$ for the $2$-adic absolute value? Since $\sqrt2 \cdot \sqrt2 = 2$, there is one possible answer, $\lvert \sqrt2 \rvert = \lvert 2 \rvert^{1/2} = 2^{-1/2}$. So $\sqrt2$ lies between the levels of $\mathbb{Q}_2$. @fig:lext-opening shows the levels of $\mathbb{Q}_2$ and of $\mathbb{Q}_2(\sqrt2)$.

::: figure fig:lext-opening {fig=t5-lext-opening width=0.95}
The levels $v = 0, 1, 2, 3$ of $\mathbb{Q}_2$ and the levels $v = 0, \frac12, 1, \dots, 3$ of $\mathbb{Q}_2(\sqrt2)$, where $\lvert x \rvert = 2^{-v(x)}$. Each level of the larger field is marked with some elements that lie on it. The element $1 + \sqrt2$ has level $0$, and $2 + \sqrt2$ has level $\frac12$.
:::

This chapter extends an absolute value from a field $K$ to a finite extension $L$. If $K$ is complete, there is exactly one way to do it, and a formula gives the answer: $\lvert a \rvert = \lvert N_{L/K}(a) \rvert^{1/n}$. Two numbers then describe the extension. The first counts the new levels, and the second counts the new residue classes. For a discrete valuation their product is the degree.

If $K$ is not complete, there can be several extensions. Each of them is an extension of the completion of $K$. So the local theory answers a global question: which places of $L$ lie over a place of $K$?

At the end we go to the algebraic closure of $\mathbb{Q}_p$. It is not complete. Its completion $\mathbb{C}_p$ is algebraically closed, and it is the $p$-adic counterpart of $\mathbb{C}$.

## Goals

After this chapter you can:

- compare two norms on a vector space of finite dimension over a complete field;
- compute the absolute value of an algebraic element from its minimal polynomial;
- find the ramification index, the residue degree and a basis of the ring $\mathcal{O}_L$;
- read the valuations of the roots of a polynomial from its Newton polygon, and split the polynomial over $K$;
- decide with Krasner's lemma that two polynomials give the same field;
- find all places of a finite separable extension over a given place, and their degrees;
- describe the action of a Galois group on places;
- say why $\bar{\mathbb{Q}}_p$ is not complete, and why $\mathbb{C}_p$ is algebraically closed.

## Prerequisites

From Chapter 1 you need places and weak approximation (@thm:labs-weak-approximation). From Chapter 2 you need the completion with its value group and residue field (@prop:lcmp-invariants), and the bound $ef \leq n$ (@lem:lcmp-ef-bound). From Chapter 3 you need the corollary of Hensel's lemma on irreducible polynomials (@cor:lhen-ends). From Chapter 4 you need the basis of a larger ring (@prop:lcdv-larger-ring). From A5 you need the [[field-norm|norm]] and the [[field-trace|trace]] of a finite extension (@def:fext-norm-trace), separable extensions and the main theorem of Galois theory.

An extension of a valued field $K$ is a field $L$ that contains $K$, with an absolute value on $L$ that has the given values on $K$. We say that the absolute value of $L$ *extends* the one of $K$. If the absolute values are nonarchimedean, $k$ and $\ell$ are the residue fields of $K$ and $L$. We write $v(x) = -\log_c\lvert x \rvert$ with a fixed $c > 1$, and $v(0) = \infty$. If the valuation of $K$ is discrete, we choose $c$ such that $v = v_K$ on $K$.
