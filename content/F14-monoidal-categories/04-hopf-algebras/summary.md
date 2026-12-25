---
title: Summary
---

- A monoid object acts on modules (@def:hpfm-module), and lax monoidal functors keep monoids and modules (@prop:hpfm-lax-monoid).
- Each map in $\mathsf{Ord}$ is a sum of iterated products. So a monoid in a strict monoidal category is the same as a strict monoidal functor from $\mathsf{Ord}$ (@thm:hpfm-universal-monoid).
- A comonoid is a monoid upside down. In a category with finite products each object has exactly one (@prop:hpfm-set-comonoid). In vector spaces it is a coalgebra.
- The maps from a comonoid to a monoid form a monoid under convolution (@prop:hpfm-convolution). Different group-like elements are linearly independent (@prop:hpfm-grouplike).
- In a bialgebra $\Delta$ and $\varepsilon$ are homomorphisms of algebras, or, what is the same, $\mu$ and $\eta$ are morphisms of coalgebras (@prop:hpfm-bialgebra).
- The antipode is the inverse of the identity under convolution. It is unique, it reverses products and coproducts, and $S^2 = 1$ if $H$ is commutative or cocommutative (@thm:hpfm-antipode).
- Hopf monoids in sets are groups (@prop:hpfm-set-hopf). A bialgebra is a Hopf algebra exactly if its shear map is bijective (@thm:hpfm-shear).
- Taft's algebra $H_{n, q}$ has dimension $n^2$ and an antipode of order $2n$ (@thm:hpfm-taft).
- The dual of a finite-dimensional Hopf algebra is a Hopf algebra (@thm:hpfm-dual).
- A Frobenius algebra is isomorphic to its dual space as a module. It also has a coproduct with $a \Delta(b) = \Delta(ab) = \Delta(a) b$ (@thm:hpfm-frobenius).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathsf{Mod}_M(\mathcal{C})$ | the category of modules over the monoid object $M$ | @sec:hpfm-monoids |
| $\mathsf{Ord}$, $\oplus$ | the category of finite ordered sets $n$, with the sum as tensor product | @sec:hpfm-monoids |
| $\mu_k$ | the product of $k$ factors in a monoid object | @sec:hpfm-monoids |
| $\Delta$, $\varepsilon$ | the coproduct and the counit | @sec:hpfm-coalgebras |
| $\sum c_1 \otimes c_2$ | the coproduct of $c$ in Sweedler notation | @sec:hpfm-coalgebras |
| $f * g$ | the convolution of $f$ and $g$ | @sec:hpfm-coalgebras |
| $G(C)$, $P(C)$ | the group-like and the primitive elements | @sec:hpfm-coalgebras, @sec:hpfm-bialgebras |
| $S$ | the antipode | @sec:hpfm-antipode |
| $\beta$ | the shear map $x \otimes y \mapsto \sum x_1 \otimes x_2 y$ | @sec:hpfm-hopf-monoids |
| $H_{n, q}$ | Taft's algebra | @sec:hpfm-taft |
| $H^*$, $\widehat{G}$ | the dual Hopf algebra, the group of characters | @sec:hpfm-frobenius |
| $\tau$, $a \tau$ | a Frobenius form, the form $x \mapsto \tau(xa)$ | @sec:hpfm-frobenius |
