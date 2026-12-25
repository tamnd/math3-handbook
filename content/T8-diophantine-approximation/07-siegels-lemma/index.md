---
title: Siegel's lemma and auxiliary polynomials
---

How well can a fraction approximate $\sqrt[3]{2}$? Liouville's theorem says that $\lvert\sqrt[3]{2} - p/q\rvert$ is at least a constant times $q^{-3}$. Is the exponent $3$ the truth, or only the limit of a method? This chapter proves Thue's theorem of 1909: for an algebraic number of degree $n \geq 3$ each exponent above $\frac n2 + 1$ allows only finitely many fractions. For $\sqrt[3]{2}$ this is $2.5$ in place of $3$. @fig:dsie-exponents compares Thue's exponent with those of four other theorems.

::: figure fig:dsie-exponents {fig=t8-dsie-exponents width=0.85}
The five exponents for the degrees $n = 2$ to $10$. For $n = 2$ they are all $2$. Siegel's exponent is equal to Thue's for $3 \leq n \leq 6$ and is smaller from $n = 7$ on.
:::

The proof is the model for all later proofs of this kind. It builds a polynomial in two variables with Siegel's lemma, and it bounds a value at two good fractions from above and from below. We first improve Siegel's lemma with successive minima. Then come the index, Thue's polynomial, a determinant, and the proof. The last two sections say what the proof does not give, and how Dyson and Roth went further.

## Goals

After this chapter you can:

- compute the five exponents for a given degree;
- compute the lattice of integer solutions of a linear system and its covolume;
- compute the index of a polynomial and use its rules;
- build Thue's polynomial and bound its coefficients;
- prove Thue's theorem with the choices in the right order;
- tell which bounds are effective, and count solutions with the gap principle.

## Prerequisites

From Chapter 1 you need successive minima and Minkowski's second theorem (@thm:dgeo-second-theorem). From Chapter 5 you need the simple Siegel lemma (@lem:dgsc-siegel), from T2 the covolume of a lattice (@def:geon-covolume), from A3 the Smith normal form (@thm:fab-smith), and from A4 Gauss's lemma (@thm:pring-gauss-lemma).
