---
title: Primary decomposition
---

In $\mathbb{Z}$ every ideal $(n)$ with $n \ge 2$ is an intersection of prime powers, and the pieces are unique: $(360) = (8) \cap (9) \cap (5)$. A4 proved that an ideal of a Noetherian ring is still an intersection of primary ideals. But in $k[x, y]$ the ideal $(x^2, xy)$ is $(x) \cap (x^2, y)$ and also $(x) \cap (x^2, y + x)$. Its zero set is the line $x = 0$, and the second piece is a fat point at the origin that can point in many directions (@fig:pdec-opening). What, then, does the ideal decide?

::: figure fig:pdec-opening {fig=a7-pdec-opening width=0.6}
The zero set of $(x^2, xy)$ is the line $x = 0$, drawn as the vertical axis. The ideal holds one more condition at the origin: the derivative in the direction of the arrow must vanish there. This fat point is the component $(x^2, y)$.
:::

The answer of this chapter has two parts. The radicals of the pieces are fixed by the ideal: they are the associated primes, the primes that occur as annihilators of single elements of $A/I$. They give the zero divisors and the minimal primes. The pieces at the minimal primes are fixed too, while the pieces at the embedded primes can move. The theory extends to submodules of a Noetherian module, and for monomial ideals one identity computes a decomposition.

## Goals

After this chapter you can:

- decide whether an ideal is primary, and use the symbolic power $\mathfrak{p}^{(n)}$ when a power of a prime is not;
- make a primary decomposition minimal, and prove that its radicals depend only on the ideal;
- find the associated primes of a module such as $\mathbb{Z}/12$ or $k[x, y]/(x^2, xy)$, and read off its zero divisors;
- tell isolated from embedded primes, and say which components of a decomposition are unique;
- decompose submodules of a finitely generated module over a Noetherian ring;
- decompose a monomial ideal such as $(xy, xz, yz)$ by splitting generators, by hand or by program.

## Prerequisites

From A4 you need [[primary-ideal|primary ideals]] and the Lasker-Noether theorem, [[noetherian-ring|Noetherian rings]], [[noetherian-module|Noetherian modules]] and [[monomial-ideal|monomial ideals]] (Chapter 11). From A4 you also need [[zero-divisor|zero divisors]] (Chapter 1) and [[unique-factorization-domain|unique factorization]] (Chapter 4). From A2 you need [[short-exact-sequence|short exact sequences]] (Chapter 2). From this book you need [[radical-ideal|radicals]], [[minimal-prime-ideal|minimal primes]] and [[irreducible-component|irreducible components]] (Chapter 1). You also need the [[ring-localization|localization]] at a prime with the [[module-support|support]] and the [[module-annihilator|annihilator]] of a module (Chapter 2), and the chain conditions of Chapter 3.
