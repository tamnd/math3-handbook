---
title: Summary
---

- A category enriched over a monoidal category $\mathcal{V}$ has hom objects in $\mathcal{V}$ (@def:enrc-category). With functors and transformations the small ones form a 2-category (@prop:enrc-two-category). Opposites and products need a braiding (@prop:enrc-opposite).
- Over $[0, \infty]$ with the sum the small enriched categories are the Lawvere metric spaces, and the enriched functors are the non-expanding maps (@prop:enrc-metric).
- A lax monoidal functor changes the base, and no braiding is needed (@thm:enrc-change).
- A closed monoidal category is enriched in itself (@thm:enrc-self). With symmetry and small limits, the transformations between two functors on a small category form an object of $\mathcal{V}$ (@prop:enrc-functor-category).
- The weak Yoneda lemma is a bijection with the points $I \to F(a)$ (@thm:enrc-weak-yoneda). The strong one is an isomorphism of $\mathcal{V}$ (@thm:enrc-strong-yoneda). For distances it is $d(x, y) = \sup_z (d(z, y) - d(z, x))^+$ (@cor:enrc-kuratowski).
- A weighted limit is an equalizer of products of cotensors, where products and equalizers are conical (@thm:enrc-weighted).
- The adjoint pairs on a metric space are the points of its completion (@thm:enrc-cauchy).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{A}(a, b)$ | the hom object of a category $\mathcal{A}$ enriched over $\mathcal{V}$ | @sec:enrc-categories |
| $f \cdot g$ | the composite $M \circ (f \otimes g)$ of two morphisms into hom objects | @sec:enrc-categories |
| $j_a$ | the unit $I \to \mathcal{A}(a, a)$ of an enriched category | @sec:enrc-categories |
| $(v - u)^+$ | the internal hom of $[0, \infty]$, equal to $\max(v - u, 0)$ and to $0$ for $u = \infty$ | @sec:enrc-lawvere |
| $F_* \mathcal{A}$ | the change of enrichment of $\mathcal{A}$ along a lax monoidal functor $F$ | @sec:enrc-base |
| $\mathcal{A}_0$ | the underlying category of $\mathcal{A}$ | @sec:enrc-base |
| $f^\flat$ | the transpose $X \otimes Y \to Z$ of a morphism $f \colon X \to [Y, Z]$ | @sec:enrc-self |
| $X \pitchfork b$ | the cotensor of the object $b$ with the object $X$ of $\mathcal{V}$ | @sec:enrc-self |
| $X \odot b$ | the tensor of the object $b$ with the object $X$ of $\mathcal{V}$ | @sec:enrc-self |
| $[\mathcal{A}, \mathcal{B}](F, G)$ | the object of the transformations between two enriched functors | @sec:enrc-self |
| $\{\phi, G\}$ | the limit of $G$ with the weight $\phi$ | @sec:enrc-weighted |
