---
title: Krull's principal ideal theorem
---

One equation in space cuts out a surface, and two cut out a curve. The twisted cubic is a curve, yet its ideal needs three generators. Two quadric surfaces contain it, but they also share a line (@fig:kpit-opening). This chapter compares two numbers attached to an ideal: how many generators it needs, and how far it cuts down the dimension. The second number is the height.

::: figure fig:kpit-opening {fig=a7-kpit-opening width=0.8}
The twisted cubic in the chart $w = 1$, where it is the curve $(z^3, z^2, z)$. The quadric surfaces $xz = y^2$ and $y = z^2$ both contain it. They also share the line $y = z = 0$, drawn dashed, so two of the three equations do not cut out the cubic by themselves.
:::

Krull's principal ideal theorem says that in a Noetherian ring a prime minimal over one element has height at most $1$. His height theorem extends this to $n$ elements and height at most $n$, and a converse shows that the bound is reached. From these come the finite dimension of every Noetherian local ring and the dimension of a polynomial ring $A[x]$. They also give a test for unique factorization by primes of height $1$, and a bound for the dimension of a fibre. Nagata's example shows that a Noetherian ring itself can have infinite dimension.

## Goals

After this chapter you can:

- use prime avoidance to find an element of an ideal outside finitely many primes;
- compute the height of an ideal from its minimal primes, and compare it with the dimension of the quotient;
- prove the principal ideal theorem by symbolic powers and lengths, and the height theorem by induction;
- bound the dimension of a Noetherian local ring by the number of generators of its maximal ideal;
- choose generators one at a time so that a prime of height $n$ is minimal over $n$ elements;
- prove that $\dim A[x] = \dim A + 1$ for a Noetherian ring $A$, and test unique factorization by primes of height $1$;
- show that the twisted cubic has height $2$ and needs three generators, and bound the dimension of a ring over a local ring by its fibre.

## Prerequisites

From A4 you need [[noetherian-ring|Noetherian rings]] with the [[hilbert-basis-theorem|Hilbert basis theorem]] (Chapter 11), and [[unique-factorization-domain|unique factorization domains]] (Chapter 4). From A6 you need [[nakayama-lemma|Nakayama's lemma]] and [[module-length|length]] (Chapters 9 and 12). From this book you need the [[prime-height|height of a prime]], the [[krull-dimension|Krull dimension]] and [[minimal-prime-ideal|minimal primes]] (Chapter 1). You also need [[ring-localization|localization]] and [[ring-map-fibre|fibres]] (Chapter 2), and Artinian rings (Chapter 3). The proofs also use [[symbolic-power|symbolic powers]] (Chapter 4), [[integral-extension|integral extensions]] (Chapter 5), and the dimension of affine algebras (Chapter 6).
