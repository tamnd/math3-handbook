---
title: Valuation rings, discrete valuation rings and Dedekind domains
---

In $\mathbb{Z}[\sqrt{-5}]$ the number $6$ is $2 \cdot 3$, and it is also $(1 + \sqrt{-5})(1 - \sqrt{-5})$. The four factors are irreducible, so the factorization of a number into irreducibles is not unique there. A4 stated a repair without proof: factor ideals in place of numbers. The ideals in the repair are lattices (@fig:dede-opening). Why does the factorization of ideals work, for which rings does it work, and how far are the ideals from being numbers?

::: figure fig:dede-opening {fig=a7-dede-opening width=0.95}
Two ideals of $\mathbb{Z}[\sqrt{-5}]$ as sublattices, drawn in the complex plane. Left: the filled points form $P = (2, 1 + \sqrt{-5})$, one half of all points. Right: the filled points form $Q = (3, 1 + \sqrt{-5})$, one third of all points. The hollow points are the rest of the ring.
:::

The answer has two parts. Near one prime, the ring is a discrete valuation ring: every nonzero element is a unit times a power of one element, so an ideal is given by one exponent. A Dedekind domain is a Noetherian domain that looks like this at every nonzero prime. There each nonzero ideal is a product of primes in one way, and the exponents are read off prime by prime. The ideal class group measures the ideals that are not principal. For $\mathbb{Z}[\sqrt{-5}]$ it has two elements, and the ideal factors of $6$ all lie in the nontrivial class. At the end the class group also classifies the finitely generated modules without torsion.

## Goals

After this chapter you can:

- decide whether a ring is a valuation ring, find its value group, and prove that the integral closure is an intersection of valuation rings;
- prove that a Noetherian local domain of dimension $1$ is a discrete valuation ring exactly when it is integrally closed;
- decide whether a domain is Dedekind, and prove that rings of integers are;
- invert a nonzero ideal, and factor it into primes by valuations;
- compute the class group of $\mathbb{Z}[\sqrt{-5}]$ with a short vector in a lattice;
- prove Steinitz's theorem on finitely generated torsion-free modules over a Dedekind domain.

## Prerequisites

From A4 you need the ring $\mathbb{Z}[\sqrt{-5}]$ with its [[ring-norm|norm]] (Chapter 3), the ideals $P$, $Q$ and $Q'$ with [[principal-ideal-domain|principal ideal domains]] (Chapter 4). You also need the Chinese remainder theorem (Chapter 7), and index and Smith normal form (Chapter 9). From A6 you need [[projective-module|projective modules]] (Chapter 3), [[local-ring|local rings]] (Chapter 9) and Nakayama's lemma (Chapter 12). From this book you need the [[krull-dimension|Krull dimension]] (Chapter 1), [[ring-localization|localization]] (Chapter 2), Noetherian rings (Chapter 3), and [[integrally-closed-domain|integrally closed domains]] with the finiteness theorem (Chapter 5). One solution uses primary decomposition (Chapter 4). From A5 you need [[separable-extension|separable extensions]] (Chapter 4), and cyclotomic fields (Chapter 7) for @exr:dede-kummer. Section 10.2 uses [[zorns-lemma|Zorn's lemma]] from A2.
