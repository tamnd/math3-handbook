---
title: The Fourier expansion on the cube
---

A function of $n$ bits is a table of $2^n$ values. This chapter writes each such table in a second way, as a polynomial in the bits, with one coefficient for each set of bits. The coefficients tell which sets of bits the function sees, and how strongly. They are the tool of the whole volume.

::: figure fig:wcub-majority {fig=d9-wcub-majority width=0.55}
The majority of three votes on the cube $\{-1, 1\}^3$. A filled corner has the value $-1$ and a hollow corner the value $1$. Each corner is labelled with its signs. The four filled corners are the inputs with at least two signs $-1$.
:::

## Goals

After this chapter you can:

- write every function on $\{-1, 1\}^n$ as a multilinear polynomial, prove that the polynomial is unique, and compute its coefficients by means or by interpolation;
- compute means, variances and the weights $W^k[f]$ with Plancherel and Parseval, and read the squared coefficients of a Boolean function as a probability distribution on sets;
- find the coefficients of a convolution, of a mean over some coordinates and of a restriction;
- derive the coefficients of the dictators, the parities, AND, the inner product modulo 2 and the majority of $n$ bits;
- compute all $2^n$ coefficients with $n 2^n$ additions and subtractions, and prove the uncertainty principle with its cases of equality for subcubes and subspaces;
- use the group $\mathbb{F}_2^n$, its subspaces and their annihilators, and the formula of Poisson for the mean on a subspace.

## Prerequisites

You need [[vector-space|vector spaces]], [[inner-product|inner products]] and [[orthonormal-basis|orthonormal bases]] with the identity for coordinates (@def:orthonormal, @prop:orth-parseval) from A1. You need a [[finite-probability-space|finite probability space]] (@def:finite-probability-space), [[expectation|expectation]], [[variance|variance]] and independence of random variables. @sec:wcub-group uses subspaces of a vector space over the field $\mathbb{F}_2$ with two elements, and the sizes of such subspaces. The [[hypercube-graph|hypercube]] $Q_n$ (@def:graph-hypercube) gives the picture of the cube.
