---
title: Summary
---

- A functor $F \colon \mathcal{C} \to \mathcal{D}$ sends objects to objects and morphisms to morphisms, and keeps sources, targets, identities and composites (@def:fnt-functor). Forgetful functors, free functors, abelianization, the path components $\pi_0$, the power set and monotone maps are functors. A functor sends isomorphisms to isomorphisms (@prop:fnt-preserves-iso), which is a test that two objects are not isomorphic.
- A contravariant functor reverses the arrows; it is a functor from $\mathcal{C}^{\mathrm{op}}$ (@def:fnt-contravariant). The dual space $V^{*}$ with the dual map $T'$, the inverse image of subsets, the open sets of a space and the ring $C(X, \mathbb{R})$ are contravariant. Each object gives a covariant and a contravariant hom-functor (@def:fnt-hom-functors).
- A functor is faithful when it is injective on each hom-set, full when it is surjective on each hom-set, and fully faithful when it is both (@def:fnt-full-faithful). A concrete category has a faithful functor to $\mathsf{Set}$ (@def:fnt-concrete). The functor $\mathrm{Mat}_K \to \mathsf{Vect}_K$ is fully faithful (@prop:fnt-mat-vect).
- A functor $\mathsf{B}G \to \mathsf{Set}$ is an action of $G$ on a set (@prop:fnt-actions), and a functor to $\mathsf{Vect}_K$ is a representation. A functor from a small category is a diagram of that shape (@ex:fnt-diagrams).
- A natural transformation $\alpha \colon F \Rightarrow G$ is a family of morphisms $\alpha_X \colon F(X) \to G(X)$ whose squares commute (@def:fnt-natural). The quotient maps $G \to G/G'$, the maps $V \to V^{**}$ (@thm:fnt-double-dual) and the determinant (@prop:fnt-determinant) are natural. Over $\mathbb{Q}$, no family of isomorphisms $V \to V^{*}$ is natural (@thm:fnt-no-natural-dual).
- A natural transformation is a natural isomorphism exactly when each component is an isomorphism (@thm:fnt-componentwise-iso).
- The functors from a small category $\mathcal{C}$ to $\mathcal{D}$ and the natural transformations form the functor category $[\mathcal{C}, \mathcal{D}]$, for a locally small $\mathcal{D}$ (@def:fnt-functor-category). The $G$-sets are $[\mathsf{B}G, \mathsf{Set}]$.
- Natural transformations also compose horizontally, $\beta \ast \alpha$ (@def:fnt-horizontal), and the two composites satisfy the interchange law (@thm:fnt-interchange).
- The small categories and the functors form the category $\mathsf{Cat}$. A functor of two variables is a functor on a product category, and it is determined by its partial functors when they commute (@thm:fnt-bifunctor). The hom-sets form a functor $\mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathsf{Set}$ (@ex:fnt-hom-bifunctor).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\pi_0(X)$ | the set of the path components of a space $X$ | @sec:fnt-functors |
| $\mathcal{P}(X)$ | the power set of a set, the set of its subsets | @sec:fnt-functors |
| $V^{*}$ | the dual space of a vector space | @sec:fnt-contravariant |
| $T'$ | the dual map of a linear map | @sec:fnt-contravariant |
| $C(X, \mathbb{R})$ | the ring of the continuous real functions on a space $X$ | @sec:fnt-contravariant |
| $F \Rightarrow G$ | a natural transformation from a functor $F$ to a functor $G$ | @sec:fnt-natural |
| $[\mathcal{C}, \mathcal{D}]$ | the functor category of two categories $\mathcal{C}$ and $\mathcal{D}$, with the functors from $\mathcal{C}$ to $\mathcal{D}$ as objects | @sec:fnt-functor-categories |
| $\beta \ast \alpha$ | the horizontal composite of two natural transformations | @sec:fnt-functor-categories |
| $\mathsf{Cat}$ | the category of small categories and functors | @sec:fnt-cat |
