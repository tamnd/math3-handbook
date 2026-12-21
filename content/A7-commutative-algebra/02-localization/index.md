---
title: Localization
---

In $\mathbb{Z}/6$ the element $2$ is not a unit. Can we make it one? If $2$ had an inverse, then $3 = \tfrac12 \cdot 2 \cdot 3 = \tfrac12 \cdot 0 = 0$. So the price of inverting $2$ is to kill $3$, and what is left is $\mathbb{Z}/3$, in which $2 \cdot 2 = 1$ (@fig:lclz-opening). The spectrum loses a point: $\operatorname{Spec}\mathbb{Z}/6$ has the two points $(2)$ and $(3)$, and the new ring keeps only $(3)$.

::: figure fig:lclz-opening {fig=a7-lclz-opening width=0.95}
Inverting $2$ in $\mathbb{Z}/6$. Each element of $\mathbb{Z}/6$ is joined to its image in $\mathbb{Z}/6[\tfrac12]$. The elements $0$ and $3$ meet, since $2 \cdot 3 = 0$. Of the two points of $\operatorname{Spec}\mathbb{Z}/6$, the point $(2)$, where $2$ vanishes, is cut away.
:::

Localization makes the elements of a chosen set into units, in the most economical way. It needs a new rule for equal fractions, since a ring may have zero divisors. Inverting one element $f$ keeps the open set $D(f)$ of the spectrum. Inverting everything outside a prime $\mathfrak{p}$ keeps the primes inside $\mathfrak{p}$, and gives a ring with one maximal ideal, the local ring at the point $\mathfrak{p}$. Many questions about modules can be asked one point at a time. The points where a module lives form its support, and the points over a given prime form a fibre. Near a point, Nakayama's lemma counts the generators a module needs.

## Goals

After this chapter you can:

- compute in a ring of fractions $S^{-1}A$ of any ring, and use its universal property;
- find the localizations of $\mathbb{Z}/n$, of $\mathbb{Z}$ and of $k[x, y]$ at elements and at primes;
- match the primes of $S^{-1}A$ with the primes of $A$ that miss $S$, and prove that $A_{\mathfrak{p}}$ is local of dimension $\operatorname{ht}(\mathfrak{p})$;
- check that a module is $0$, or that a sequence is exact, one prime at a time;
- compute the support of a module, and the fibres of a ring map such as $\mathbb{Z} \to \mathbb{Z}[i]$;
- find the number of generators of a module near a prime, from its Fitting ideals.

## Prerequisites

You need Chapter 1: the [[prime-spectrum|spectrum]], the sets $V(I)$ and $D(f)$ of the [[zariski-topology|Zariski topology]], and the [[krull-dimension|Krull dimension]] with the [[prime-height|height]]. From A4 you need [[multiplicative-set|multiplicative sets]] and the [[ring-of-fractions|ring of fractions]] of a domain (Chapter 3), with [[noetherian-ring|Noetherian rings]] (Chapter 11). From A6 you need the [[localized-module|localized module]] with its exactness (Chapter 7), the [[tensor-product-modules|tensor product]] with [[extension-of-scalars|extension of scalars]] (Chapter 5), the [[fitting-ideal|Fitting ideals]] (Chapter 8), [[local-ring|local rings]] (Chapter 9) and [[nakayama-lemma|Nakayama's lemma]] (Chapter 12).
