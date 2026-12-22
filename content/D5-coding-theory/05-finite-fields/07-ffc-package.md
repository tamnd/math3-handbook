---
title: The package gf
---

The programs of Chapters 6 to 13 use the Go package `gf` in `examples/D5/gf`. It holds the algorithms of this chapter for fields with at most $2^{16}$ elements.

## Elements and polynomials

An element of $\mathbb{F}_{p^m}$ is an integer from $0$ to $q - 1$. Its digits in base $p$ are the coefficients of a polynomial of degree less than $m$, with the constant term as the last digit. So for $p = 2$ an element is a string of bits, and 0 and 1 are the zero and the one of the field.

- `New(p, mod)` makes the field of an irreducible polynomial over $\mathbb{F}_p$, and `Of(q)` chooses a primitive polynomial.
- `Add`, `Sub`, `Mul`, `Inv`, `Div`, `Pow`, `Trace`, `Exp`, `Log` and `Zech` compute with elements, and `Root(n)` has order $n$.
- A `Poly` lists its coefficients with the constant term first. `PolyMul`, `PolyDivMod`, `PolyGCD`, `Euclid`, `Eval`, `Interpolate`, `Chien` and `Roots` work on it.
- `Primitive`, `MinPoly`, `Cosets` and `Fourier` are the other algorithms of this chapter.

## What the tests check

The tests compare the package with the tables of A5 for $\mathbb{F}_{16}$ and $\mathbb{F}_9$. They check the numbers of this chapter, the rules of the transform and the degrees of @prop:ffc-euclid-degrees on random input. For $q = 2, 3, 4, 5$ and every $n \le 63$ coprime to $q$ with a splitting field of at most $2^{16}$ elements, the product of the minimal polynomials is $x^n - 1$.

## What this chapter left out

A normal basis consists of the conjugates of one element. In it the map $a \mapsto a^q$ rotates the coordinates, which is useful in hardware. Other methods serve fields that are too large for tables. Lidl and Niederreiter [@lidl1997] treat normal bases.

::: check chk:ffc-package
1. Which integer stands for $2x + 1$ in $\mathbb{F}_9 = \mathbb{F}_3[x]/(x^2 + x + 2)$?
2. Why does `Of(256)` not return the field of AES?
:::
