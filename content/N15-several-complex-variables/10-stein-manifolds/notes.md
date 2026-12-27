---
title: Notes
---

## History

Karl Stein introduced these manifolds in 1951, in a paper on the second problem of Cousin [@stein1951]. In May 1952 Cartan stated Theorems A and B for them in his seminar in Paris and proved them in two talks. The text says that a good part of the progress since his paper of 1950 is due to Serre [@cartan1952]. The proof goes by induction on the real dimension of a cube, as in @sec:stei-box. In June 1952 Serre spoke in the same seminar on applications. His talk contains @thm:stei-serre and the statement on $H^q(X, \mathbb{C})$ in @cor:stei-topology [@serre1952].

The first case of Oka's principle is older. In 1939 Oka showed for domains of holomorphy that the second problem of Cousin has a holomorphic solution if it has a continuous one. Grauert proved the case of vector bundles in 1958 [@grauert1958b]. In the same year he solved the Levi problem for manifolds [@grauert1958]. The survey [@forstnericlarusson2011] tells this history and the later one.

## Where it goes

@cor:stei-extension extends a function from a hyperplane and gives no bound for the result. Chapter 12 asks for the best bound. It also has a coherent sheaf of ideals that comes from a weight. In algebraic geometry affine varieties have the role of Stein manifolds, and Serre's theorem on affine schemes is the counterpart of Theorem B. G13 and G14 have this theory. On a compact manifold with a Kähler form the groups $H^{p, q}(X)$ are not $0$ in general, and they tell much about the topology. This is a subject of G15.

## Other books

Hörmander has one chapter on Stein manifolds and one on coherent sheaves on them [@hormander1990]. Demailly defines Stein manifolds in his first chapter, with a weaker condition on separation, and proves Grauert's theorem by estimates in $L^2$ [@demailly2012].

## Lean

Mathlib has complex manifolds as manifolds over $\mathbb{C}$, and @prop:stei-constant is `MDifferentiable.exists_eq_const_of_compactSpace` [@mathlib2026]. Sheaf cohomology on a site is `CategoryTheory.Sheaf.H`. We know no definition of a Stein manifold there. Before one can state Theorem B, one needs coherent analytic sheaves.
