---
title: Ramification and the Kummer-Dedekind theorem
---

For which primes $p$ does the congruence $x^2 \equiv -5 \pmod p$ have a solution? For $3$, $7$, $23$, $29$ and $41$ it has one, and for $11$, $13$, $17$, $19$, $31$ and $37$ it has none. In @fig:ramk-opening the primes below $100$ stand in the columns of their least residues modulo $20$. The two kinds of primes never share a column. So the prime $p$ enters the answer only by its residue modulo $20$, and a finite table replaces infinitely many questions. Why does $20$ know the answer?

::: figure fig:ramk-opening {fig=t2-ramk-opening width=0.95}
The primes below $100$ that are prime to $20$, each in the column of its residue modulo $20$. A filled point is a prime $p$ for which $x^2 \equiv -5 \pmod p$ has a solution, and a hollow point is a prime for which it has none. Every column has only one kind.
:::

The question is about ideals. The congruence has a solution exactly when the ideal $(p)$ of $\mathbb{Z}[\sqrt{-5}]$ is a product of two primes. This chapter asks for the factors of $(p)$ in the ring $\mathcal{O}_K$ of any number field $K$. A polynomial modulo $p$ gives them, and the discriminant $d_K$ says for which $p$ a factor is repeated. If $K$ is a Galois extension of $\mathbb{Q}$, then almost every $p$ also has an element of the Galois group, its Frobenius element, whose order is the degree of the residue fields. At the end this element explains the table modulo $20$, and it proves quadratic reciprocity.

## Goals

After this chapter you can:

- find the primes of $\mathcal{O}_K$ over a prime number $p$ from the factors of a polynomial modulo $p$, with their ramification indices and residue degrees;
- decide with Dedekind's criterion if $p$ divides the index of an integer, and show that a field has no power integral basis;
- say which primes ramify in $K$, from the discriminant, and how strongly they ramify, from the different;
- describe the action of a Galois group on the primes over $p$ by the decomposition group and the inertia group;
- compute Frobenius elements in cyclotomic fields and in the splitting field of a cubic;
- prove quadratic reciprocity from the action of a Frobenius element on a quadratic subfield;
- predict how often each shape of splitting occurs, and say when a congruence on $p$ decides it.

## Prerequisites

From this volume you need the [[ring-of-integers|ring of integers]] and an [[integral-basis|integral basis]] (Chapter 1), the discriminant $d_K$ and the [[index-of-algebraic-integer|index]] of an integer (Chapter 2), and the norm of an ideal (Chapter 3). From A7 you need [[dedekind-domain|Dedekind domains]], the valuations $v_{\mathfrak{p}}$ and [[discrete-valuation-ring|discrete valuation rings]] (Chapter 10), with [[ring-localization|localization]] (Chapter 2). From A5 you need the [[galois-group|Galois group]] of an extension (Chapter 6), [[finite-field|finite fields]] with their [[frobenius-automorphism|Frobenius automorphism]] (Chapter 5) and [[cyclotomic-field|cyclotomic fields]] (Chapter 7). From T1 you need the [[legendre-symbol|Legendre symbol]]. Some proofs also use Cauchy's theorem and Burnside's lemma from A3, and from A4 the Chinese remainder theorem and modules over a principal ideal domain.

In this chapter $\sigma$ and $\tau$ are elements of a Galois group. A prime of $K$ is a nonzero prime ideal of $\mathcal{O}_K$, and a prime without another word is a prime number.
