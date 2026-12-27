---
title: Notes
---

## History

The notes of Chapter 4 tell the story of the Levi problem from 1910 to 1954. Here are its other parts. The volume of Behnke and Thullen of 1934 named three main problems: the one of Levi, the two of Cousin, and approximation [@noguchi2018]. The first Cousin problem had been solved by Cousin in 1895 for products of plane domains [@cousin1895; @norguet1954]. By the account of Oka this stayed the only case for a long time, until a formula of Weil of 1935 gave a new way [@oka1953].

Oka solved the problems of Cousin and of approximation on domains of holomorphy in papers of the years 1936 to 1939, and the first two are [@oka1936; @oka1937]. His method embeds the domain in a polydisc of higher dimension [@noguchi2018]. The solutions of the Levi problem in all dimensions are by Oka, Bremermann and Norguet [@oka1953; @bremermann1954; @norguet1954]. The way in this chapter is younger: it is the one of Hörmander, with weights in the place of integral formulas [@hormander1965; @hormander1990].

## Where it goes

Chapter 10 puts both Cousin problems into one language: the differences $g_{ij}$ are cocycles, the first problem is about $H^1(\Omega, \mathcal{O})$, and the obstacle in the second one is a class in $H^2(\Omega, \mathbb{Z})$. There Stein manifolds take the place of the domains of holomorphy. In Chapter 11 the function of @exr:lvpb-peak helps to find the growth of the Bergman kernel at the boundary. Chapter 12 proves @thm:lvpb-hyperplane again, now with a bound.

## Link: weights in the theory of solvability

In N9, Section 11.5 solves $P(\partial) E = \delta$ for each operator $P \ne 0$ with constant coefficients. The proof multiplies by a factor $e^{\lambda \eta \cdot x}$, and this moves the operator away from the zeros of its symbol. Here the factor $e^{-\varphi}$ changes the adjoint of $\bar\partial$, and the Levi form of $\varphi$ gives the lower bound. In both cases the solution pays with growth: it may be large where the weight allows it. In @lem:lvpb-separate this price is the gain, since we choose the place.

## Other books

Hörmander [@hormander1990] proves the theorem in Sections 4.2 to 4.4, and the Cousin problems for Stein manifolds are in his Chapter V. Range [@range1986, Chapter VI] and Krantz [@krantz2001, Chapter 5] give other proofs. The open book of Demailly [@demailly2012] deduces the solution also from the division theorem of Skoda.

## Lean

Mathlib has the maximum principle in the form that @exr:lvpb-lean uses, `Complex.norm_le_of_forall_mem_frontier_norm_le` [@mathlib2026]. We did not find holomorphic convexity, pseudoconvexity, the approximation theorem of Runge or the Cousin problems there.
