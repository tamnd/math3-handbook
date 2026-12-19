---
title: Notes
---

## History

Diophantus and Fermat made new rational points on cubics from old ones by lines through known points. Euler used the same device for sums of two cubes, and André Weil follows these steps from Diophantus to Legendre [@weil1984]. None of them spoke of a group.

Henri Poincaré asked it in 1901 [@poincare1901]. He added points on a cubic of genus 1 by the chord and the tangent, and asked for the least number of points from which all rational points come. That number became the rank, and Chapter 4 proves Mordell's answer that it is finite.

Arthur Cayley stated a version of the theorem of @sec:glaw-associativity in 1843, and Isaak Bacharach corrected it in 1886. The case of two cubics is older and is often credited to Michel Chasles.

Trygve Nagell gave in 1928 an explicit way to bring a cubic of genus 1 with a rational point to a Weierstrass equation [@nagell1928]. His reduction is @thm:glaw-cubic-to-weierstrass, with the extra step of @exr:glaw-nagell when the point is not a flex.

The general Weierstrass equation was set up so that the theory works in every characteristic, including reduction modulo 2 and 3. J. W. S. Cassels gave a short course that starts from the group law of a cubic [@cassels1991], and Dale Husemöller wrote out the long form and its normal forms in full [@husemoller2004].

## Where it goes

Chapter 3 finds the points of finite order of $E(\mathbb{Q})$ and reduces curves modulo primes, where $\Delta$ finds the bad primes. Chapter 4 proves Mordell's theorem, and Chapter 5 computes the rank by descent.

Chapter 6 bounds $\#E(\mathbb{F}_p)$ by Hasse's theorem, and Chapter 7 uses these groups for cryptography and factoring, built on `examples/T4/ellcurve`. Chapter 8 returns to $E(\mathbb{C})$, and Chapter 9 studies the maps that respect the group law and the j-invariant.

## Other books

[@silvermantate2015, Chapter 1] draws the group law at the level of this chapter and explains associativity by the eight-point theorem. [@cassels1991] adds the $p$-adic numbers, and [@husemoller2004] gives the long Weierstrass equation and its normal forms in full.

In Mathlib [@mathlib2026], a Weierstrass equation is a `WeierstrassCurve`, with `WeierstrassCurve.Δ` and `WeierstrassCurve.j`. The instance `WeierstrassCurve.Affine.Point.instAddCommGroup` is @thm:glaw-group-law. @thm:glaw-j-classifies is `WeierstrassCurve.exists_variableChange_of_j_eq`. Mathlib proves associativity through the class group of the coordinate ring.

## Links

N5, Chapter 13 builds the elliptic curve over $\mathbb{C}$ from a lattice, and its addition theorem (@thm:ell-addition) is the group law of this chapter over $\mathbb{C}$. A3, Chapter 8 gives the structure of finite abelian groups (@thm:fab-structure), which describes the groups $E(\mathbb{F}_p)$ of @sec:glaw-fields. A5, Chapter 10 defines the discriminant of a polynomial (@def:cgal-discriminant), and @def:glaw-discriminant is 16 times the discriminant of the cubic.
