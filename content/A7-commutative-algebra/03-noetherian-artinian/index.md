---
title: Noetherian and Artinian rings
---

In $\mathbb{Z}$ a rising chain of ideals $(12) \subsetneq (6) \subsetneq (3) \subsetneq (1)$ must stop, since each step divides the generator by a number greater than $1$. A falling chain behaves differently: $(2) \supsetneq (4) \supsetneq (8) \supsetneq \cdots$ goes on forever. In $\mathbb{Z}/12$ both kinds of chain stop, as there are only six ideals. In $k[x_1, x_2, \dots]$ neither kind stops (@fig:nart-opening).

::: figure fig:nart-opening {fig=a7-nart-opening width=0.95}
Chains of ideals. In $\mathbb{Z}$ a rising chain ends at the whole ring, and the falling chain of the powers of $2$ has no end. In $\mathbb{Z}/12$ the same falling chain stops at $(4)$, since $8 = 2 \cdot 4$ and $4 = 2 \cdot 8$ there.
:::

The two conditions on chains are not on an equal footing. We prove that a ring whose falling chains stop is a ring whose rising chains stop and whose primes are all maximal. Such a ring splits into finitely many local pieces, one for each point of its spectrum. Each piece has finite length, and the lengths, measured with the residue fields, add up to the dimension of a finite algebra over a field. On the Noetherian side we meet Noetherian induction and Cohen's theorem, which tests the condition on the primes.

## Goals

After this chapter you can:

- prove that quotients, localizations and finitely generated algebras of a Noetherian ring are Noetherian, and argue by Noetherian induction;
- test whether a ring is Noetherian by looking at its prime ideals only;
- prove that a ring is Artinian exactly when it is Noetherian of dimension $0$;
- split an Artinian ring such as $\mathbb{Z}/360$ or $\mathbb{F}_5[x]/(x^4 - 1)$ into local rings, and find its idempotents;
- compute the length of an Artinian local ring such as $k[x, y]/(x^2, xy, y^3)$;
- relate the dimension of a finite algebra over a field to the lengths and residue fields of its local factors.

## Prerequisites

From A4 you need [[noetherian-ring|Noetherian rings]] with the [[ascending-chain-condition|ascending chain condition]], [[artinian-ring|Artinian rings]] and the Hilbert basis theorem (Chapter 11), [[monomial-ideal|monomial ideals]] (Chapter 11), and the [[ring-chinese-remainder|Chinese remainder theorem]] with [[idempotent-element|idempotents]] (Chapter 7). From A6 you need the [[module-length|length]] of a module of [[finite-length-module|finite length]] (Chapter 9), [[local-ring|local rings]] (Chapter 9) and the [[jacobson-radical|Jacobson radical]] (Chapter 12). From this book you need the [[nilradical|nilradical]] and the [[krull-dimension|Krull dimension]] (Chapter 1), and the [[ring-localization|localization]] at a prime (Chapter 2). [[zorns-lemma|Zorn's lemma]] appears in @sec:nart-cohen.
