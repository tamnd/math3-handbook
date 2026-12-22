---
title: Notes
---

## History

Hensel introduced the new numbers in a note of 1897 [@hensel1897]. He started from power series: a function of one variable has an expansion at each point, and a number should have one at each prime. His book of 1908 builds the theory of algebraic numbers on them [@hensel1908]. Ostrowski found all absolute values on $\mathbb{Q}$ [@ostrowski1916], and Strassmann studied the values of $p$-adic power series [@strassmann1928].

Hasse compared the numbers that a quadratic form represents over $\mathbb{Q}$ with those that it represents over $\mathbb{R}$ and all $\mathbb{Q}_p$ [@hasse1923]. For three variables the arithmetic was already in Legendre's theorem. Selmer studied the equations $ax^3 + by^3 + cz^3 = 0$ and found that the principle fails there [@selmer1951].

The theorem on $x^2 + 7 = 2^n$ carries the names of Ramanujan and Nagell. Nagell published a proof in Norwegian in 1948 [@nagell1948] and gave it in English in 1961 [@nagell1961]. He works in $\mathbb{Q}(\sqrt{-7})$ as we do. Then a congruence modulo $7$ leaves three classes of exponents modulo $42$, and he treats each of them. Our second half uses Skolem's method [@skolem1934a] instead.

## Where it goes

T5 studies the extensions of $\mathbb{Q}_p$ and proves the Hasse-Minkowski theorem in all dimensions. T6 uses all completions of a number field together. The equation of Selmer belongs to T4 Elliptic Curves, and approximation at several places to T8.

In Mathlib [@mathlib2026] the ring $\mathbb{Z}_p$ is `PadicInt` and the field is `Padic`. Ostrowski's theorem is `Rat.AbsoluteValue.equiv_real_or_padic`. @thm:padl-hensel is `hensels_lemma`, with the same hypothesis. The product formula for number fields is `NumberField.prod_abs_eq_one`. The list of all places of a number field came into Mathlib in December 2026, after the version that we cite. We found no proof there of Strassmann's theorem or of the theorem on $x^2 + 7 = 2^n$.

## Other books

[@gouvea1997] is a slow first course with many problems. [@koblitz1984] goes on to analysis over $\mathbb{Q}_p$ and to zeta functions. [@serre1973] proves the Hasse-Minkowski theorem in a few pages. [@neukirch1999, Chapter II] treats absolute values and completions of number fields in general.
